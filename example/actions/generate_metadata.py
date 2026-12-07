import configparser
import os
import json
import traceback
import example.db.sqlite_db as db
from typing import List, Dict, Any
from dotenv import load_dotenv

config = configparser.ConfigParser()
config.read(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'plugin.cfg'))
metadata_output_path = config.get(section='METADATA', option='OUTPUT_PATH')

load_dotenv()


def generate_metadata(project_name: str, lims_project_id: int):
    """
    Pull, process and store metadata for a FandanGO project
    This function fetches project, sample, and dataset information from the LIMS,
    processes it, and generates a metadata JSON file for the specified project. 
    The path of the file is then stored in the local project database.

    Args:
        project_name (str): FandanGO project name
        lims_project_id (int): project id in the LIMS system

    Returns:
        success (bool): if everything went ok or not
        info (dict): info regarding success or failure, including metadata path if successful
    """

    print(f'FandanGO will create metadata for FandanGO project {project_name} from the LIMS for project with id {lims_project_id}...')
    success = False
    info = None

    try:
        projects = fetch_projects(lims_project_id)
        project_ids = [p.id for p in projects]

        experiments = fetch_experiments(project_ids)

        datasets = fetch_datasets(project_ids, [s.id for s in experiments])

        all_data = {
            'Project': [process_projects(p) for p in projects],
            'Experiments': [process_experiments(e) for e in experiments],
            'Datasets': [process_datasets(d) for d in datasets],
        }

        metadata_path = os.path.join(metadata_output_path, f'{project_name}_metadata.json')
        os.makedirs(os.path.dirname(metadata_path), exist_ok=True)

        with open(metadata_path, 'w') as metadata_file:
            json.dump(all_data, metadata_file, indent=4)
        success = True
        db.update_project(project_name, 'metadata_path', metadata_path)
        info = {'metadata_path': metadata_path}

    except Exception:
        success = False
        info = f'... metadata could not be retrieved from LIMS for project with id ({lims_project_id}).'
        if os.getenv('DEV') == 'LOCAL':
            print(traceback.format_exc())

    return success, info


def fetch_projects(project_id: int) -> List[dict]:
    """Retrieve project details from LIMS for the given project ID."""
    # This is a placeholder for fetching project metadata from the LIMS.
    return [{
        'id': project_id,
        'name': f'Project {project_id}',
        'createdOn': '2024-01-01',
        'notes': 'Sample project notes',
        'owner': {'name': 'Owner Name'},
        'relations': {'datasets': {'count': 0}, 'samples': {'count': 0}},
        'uid': f'UID-{project_id}',
    }]


def fetch_experiments(lims_project_ids: List[int]) -> List[dict]:
    """Retrieve experiment details from LIMS for the given project ID."""
    # This is a placeholder for sample metadata from the LIMS.
    return [
        {
            'id': 1,
            'name': 'Sample 1',
            'createdOn': '2024-01-01',
            'notes': 'Sample notes',
            'owner': {'name': 'Owner Name'},
            'projects': lims_project_ids,
            'relations': {'datasets': {'count': 0}},
            'uid': 'UID-1',
            '_slack': {'customType': {'name': 'Custom Type'}, 'customValues': [{'content': []}]}
        },
        {
            'id': 2,
            'name': 'Sample 2',
            'createdOn': '2024-01-02',
            'notes': 'Sample notes for Sample 2',
            'owner': {'name': 'Owner Name'},
            'projects': lims_project_ids,
            'relations': {'datasets': {'count': 0}},
            'uid': 'UID-2',
            '_slack': {'customType': {'name': 'Custom Type'}, 'customValues': [{'content': []}]}
        }
    ]


def fetch_datasets(lims_project_ids: List[int], sample_ids: List[int]) -> List[dict]:
    """Retrieve dataset details from LIMS for the given project ID."""
    # This is a placeholder for fetching dataset metadata from the LIMS.
    return [
        {
            'id': 1,
            'name': 'Dataset 1',
            'createdOn': '2024-01-01',
            'acquisitionDate': '2024-01-01',
            'automaticName': 'Auto Name 1',
            'claimed': True,
            'createdOn': '2024-01-01',
            'format': {'id': 1, 'name': 'Format 1'},
            'instrument': {'name': 'Instrument 1'},
            'method': {'name': 'Method 1'},
            'notes': 'Dataset notes',
            'operators': [{'name': 'Operator 1'}],
            'experiment_id': 1,
            'projects': lims_project_ids,
            'source': 'Source 1',
            'sourceBaseDirectory': '/base/dir',
            'sourceRelativeDirectory': '/relative/dir',
            'uid': 'UID-1',
            'parameters': {'param1': 'value1'}
        }
    ]


def process_projects(project: dict) -> dict:
    # Here you can add any processing logic for the project if needed.
    return project


def process_experiments(experiment: dict) -> dict:
    # Here you can add any processing logic for the experiment if needed.
    return experiment


def process_datasets(dataset: dict) -> dict:
    # Here you can add any processing logic for the dataset if needed.
    return dataset


def perform_action(args):
    success, info = generate_metadata(args['name'], args['lims_project_id'])
    results = {'success': success, 'info': info}
    return results
