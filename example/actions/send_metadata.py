import json
import os
import traceback
import example.db.sqlite_db as db
from datetime import datetime
from dotenv import load_dotenv
from fGOaria import AriaClient, Field
from constants import PROJECT_EMBARGO_YEARS

load_dotenv()

def send_metadata(project_name: str, visit_id: int):
    """
    Send FandanGO project metadata to ARIA

    Args:
        project_name (str): FandanGO project name
        visit_id (int): ARIA visit ID

    Returns:
        success (bool): if everything went ok or not
        info (dict): bucket, record and field ARIA data
    """

    print(f'FandanGO will send metadata for {project_name} project to ARIA...')
    success = True
    info = None

    try:
        metadata_path = db.get_project_value(project_name, "metadata_path", "")
        os.makedirs(os.path.dirname(metadata_path), exist_ok=True)

        print('Connecting to ARIA...')
        aria = AriaClient(True)
        aria.login()
        print('✓ Connected to ARIA')

        print(f'Getting visit {visit_id}...')
        visit = aria.new_data_manager(int(visit_id), 'visit', True)
        print(f'✓ Got visit {visit_id}')

        today = datetime.today()
        embargo_date = datetime(today.year + PROJECT_EMBARGO_YEARS, today.month, today.day).strftime('%Y-%m-%d')

        print(f'Creating bucket embargoed until {embargo_date}...')
        bucket = visit.create_bucket(embargo_date)
        print(f'✓ Created bucket {bucket.id}')

        print('Creating record...')
        record = visit.create_record(bucket.id, 'LOGS')
        print(f'✓ Created record {record.id}')

        if not os.path.exists(metadata_path):
            raise Exception(f'Experiment metadata not found at {metadata_path}')

        # experiment metadata
        with open(metadata_path, 'r') as file:
            metadata = json.load(file)

        for experiment in metadata['Experiments']:
            print(f'Sending experiment {experiment["Sample Name"]} ...')
            field = Field(record.id, 'JSON', experiment)
            visit.push_safe_cli(field)
            print(f'✓ Experiment field {experiment["Sample Name"]} created')
            if not isinstance(field, Field):
                success = False

        for dataset in metadata['Datasets']:
            print(f'Sending experiment dataset {dataset["Automatic Name"]} ...')
            field = Field(record.id, 'JSON', dataset)
            visit.push_safe_cli(field)
            print(f'✓ Experiment dataset field {dataset["Automatic Name"]} created')
            if not isinstance(field, Field):
                success = False

    except Exception as e:
        success = False
        info = { 'error': str(e) }
        # if os.getenv('DEV') == 'LOCAL':
        print(traceback.format_exc())

    if success:
        print(f'Successfully sent metadata for project {project_name} to ARIA!')
        info = {'bucket': bucket.__dict__}

    return success, info


def perform_action(args):
    success, info = send_metadata(args['name'], args['visit_id'])
    results = {'success': success, 'info': info}
    return results
