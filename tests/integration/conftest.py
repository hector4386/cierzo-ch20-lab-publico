import pytest
from databricks.connect import DatabricksSession


@pytest.fixture(scope="session")
def spark():
    # En local necesita DATABRICKS_SERVERLESS_COMPUTE_ID=auto o serverless_compute_id en el perfil.
    return DatabricksSession.builder.getOrCreate()