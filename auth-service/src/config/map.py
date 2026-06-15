from src.config.dev import DevConfig
from src.config.prod import ProdConfig
from src.config.test import TestingConfig


config_map = {
    'development': DevConfig,
    'production': ProdConfig,
    'testing': TestingConfig
}
