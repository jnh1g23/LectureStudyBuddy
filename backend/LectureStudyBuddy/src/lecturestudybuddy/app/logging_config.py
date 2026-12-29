import logging.config
def configure_logging(log_level : str):

    LOGGING_CONFIG = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'standard': {
                'format': '%(asctime)s [%(levelname)s] %(name)s %(message)s'
            }
        },
        'handlers': {
            'default': {
                'formatter': 'standard',
                'class' : 'logging.StreamHandler',
                'stream' : 'ext://sys.stdout'
            },
        },
        'loggers': { 
            'lecturestudybuddy': {'level': log_level}
        },
        'root': {
            'handlers':['default'],
            'level': 'WARNING'
        }
    }

    logging.config.dictConfig(LOGGING_CONFIG)
