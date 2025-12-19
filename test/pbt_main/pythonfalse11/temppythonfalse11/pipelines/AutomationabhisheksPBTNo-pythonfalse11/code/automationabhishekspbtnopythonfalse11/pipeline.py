from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from automationabhishekspbtnopythonfalse11.config.ConfigStore import *
from automationabhishekspbtnopythonfalse11.functions import *
from prophecy.utils import *
from automationabhishekspbtnopythonfalse11.graph import *

def pipeline(spark: SparkSession) -> None:
    df_s3_source_dataset = s3_source_dataset(spark)
    register_customer_lookup(spark, df_s3_source_dataset)
    df_select_all_tempview = select_all_tempview(spark, df_s3_source_dataset)
    df_append_config_to_names = append_config_to_names(spark, df_s3_source_dataset)
    df_pass_through_with_log = pass_through_with_log(spark, df_append_config_to_names)

def main():
    spark = SparkSession.builder.enableHiveSupport().appName("AutomationabhisheksPBT-pythonfalse11").getOrCreate()
    Utils.initializeFromArgs(spark, parse_args())
    spark.conf.set("prophecy.metadata.pipeline.uri", "pipelines/AutomationabhisheksPBTNo-pythonfalse11")
    spark.conf.set("spark.default.parallelism", "4")
    spark.conf.set("spark.sql.legacy.allowUntypedScalaUDF", "true")
    registerUDFs(spark)
    
    MetricsCollector.instrument(
        spark = spark,
        pipelineId = "pipelines/AutomationabhisheksPBTNo-pythonfalse11",
        config = Config
    )(
        pipeline
    )

if __name__ == "__main__":
    main()
