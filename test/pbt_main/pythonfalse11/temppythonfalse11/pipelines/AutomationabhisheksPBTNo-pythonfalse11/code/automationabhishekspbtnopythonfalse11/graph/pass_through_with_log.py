from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from automationabhishekspbtnopythonfalse11.config.ConfigStore import *
from automationabhishekspbtnopythonfalse11.functions import *

def pass_through_with_log(spark: SparkSession, in0: DataFrame) -> DataFrame:
    print("Successfully Executed Son.")
    out0 = in0

    return out0
