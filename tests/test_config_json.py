
import pytest

@pytest.mark.skip(reason="not implemented")
@pytest.mark.CLI
def test_config_json(config):
    print(config.env)
    print(config.data)

