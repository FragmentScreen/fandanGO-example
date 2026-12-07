# pyrefly: ignore [missing-import]
import core
from example.constants import (
    ACTION_GENERATE_METADATA, ACTION_SEND_METADATA, ACTION_PRINT_PROJECT
)
from example.actions import (
    generate_metadata, send_metadata, print_project
)


class Plugin(core.Plugin):

    @classmethod
    def define_args(cls):

        cls.define_arg(ACTION_GENERATE_METADATA, {
            'help': {
                'usage': '--lims-project-id LIMS_PROJECT_ID',
                'epilog': '--lims-project-id 123',
            },
            'args': {
                'lims-project-id': {
                    'help': 'ID for the experimental project as recorded in the LIMS',
                    'required': True
                }
            }
        })

        cls.define_arg(ACTION_SEND_METADATA, {
            'help': {
                'usage': '--visit-id VISIT_ID',
                'epilog': '--visit-id 2'
            },
            'args': {
                'visit-id': {
                    'help': 'ARIA visit id',
                    'required': True
                }
            }
        })

    @classmethod
    def define_methods(cls):
        cls.define_method(ACTION_GENERATE_METADATA, generate_metadata.perform_action)
        cls.define_method(ACTION_SEND_METADATA, send_metadata.perform_action)
        cls.define_method(ACTION_PRINT_PROJECT, print_project.perform_action)