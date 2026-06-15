from src.config import required_env

from src.app import create_app

from src.config.map import config_map

env = required_env('FLASK_ENV', 'development')

app = create_app(config_map[env])
