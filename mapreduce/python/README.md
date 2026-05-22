# Jobs MapReduce Python (Hadoop Streaming) — CAT

Scripts pour les TPs Big Data (Master Data Science). Format d'entrée : `purchases.txt` (champs séparés par tabulation).

## Prérequis

- Python 3 installé sur chaque nœud du cluster (`sudo apt install -y python3`)
- Hadoop 3.4.x avec `hadoop-streaming*.jar` sous `$HADOOP_HOME/share/hadoop/tools/lib/`
- Scripts exécutables : `chmod +x mapreduce/python/**/*.py`

## Structure

| Dossier | Analyse |
|---------|---------|
| `total_sales_by_city/` | CA total par ville |
| `total_sales_by_payment/` | CA total par moyen de paiement |
| `total_sales_by_category/` | CA total par catégorie |
| `transaction_count_by_city/` | Nombre de transactions par ville |
| `common/reducer_sum.py` | Reducer commun (somme) pour les jobs CA |
| `common/reducer_count.py` | Reducer commun (comptage) |

## Exemple — CA par ville

Depuis la racine du dépôt (ou après copie des scripts sur le master) :

```bash
STREAM_JAR=$(find "$HADOOP_HOME" -name 'hadoop-streaming*.jar' | head -1)

hdfs dfs -mkdir -p /input
hdfs dfs -put -f purchases.txt /input/
hdfs dfs -rm -r -f /output-ca-ville

hadoop jar "$STREAM_JAR" \
  -files mapreduce/python/total_sales_by_city/mapper.py,mapreduce/python/common/reducer_sum.py \
  -mapper mapper.py \
  -reducer reducer_sum.py \
  -input /input/purchases.txt \
  -output /output-ca-ville \
  -numReduceTasks 1

hdfs dfs -cat /output-ca-ville/part-*
```

## Autres jobs

Adapter `-files`, le chemin du `mapper.py` et le répertoire de sortie :

| Job | Mapper | Reducer | Sortie HDFS suggérée |
|-----|--------|---------|----------------------|
| CA par paiement | `total_sales_by_payment/mapper.py` | `reducer_sum.py` | `/output-ca-paiement` |
| CA par catégorie | `total_sales_by_category/mapper.py` | `reducer_sum.py` | `/output-ca-categorie` |
| Nb transactions / ville | `transaction_count_by_city/mapper.py` | `reducer_count.py` | `/output-nb-par-ville` |
