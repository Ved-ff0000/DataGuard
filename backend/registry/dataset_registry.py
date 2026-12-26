import copy
datasets = {
    "ABC-CUST-001": {
        "name": "customers",
        "description": "Customer information",
        "format": "CSV",
        "version": 1,
        "status": "active"
    }
}

def dataset_exists(dataset_id):
    if dataset_id in datasets:
        return True
    return False
form = ['xlsx','csv','json']
def register_dataset(dataset_id, name, description, format):

    if not isinstance(dataset_id, str) or not dataset_id.strip():
        return False

    if not isinstance(name, str) or not name.strip():
        return False

    if not isinstance(format, str) or format.lower() not in form:
        return False

    dataset_id = dataset_id.strip()
    name = name.strip()
    format = format.lower()

    if dataset_exists(dataset_id):
        return False

    datasets[dataset_id] = {
        "name": name,
        "description": description,
        "format": format,
        "version": 1,
        "status": "active"
    }

    return True

def get_dataset(dataset_id):
    new_data = copy.deepcopy(datasets.get(dataset_id))
    return new_data

def update_dataset(dataset_id,name):
    if not dataset_exists( dataset_id):
        return False
    datasets[dataset_id]["name"] = name
    return True

def list_datasets():
    new_data = copy.deepcopy(dict(datasets))
    return new_data

def deactivate_dataset(dataset_id):
    if dataset_exists(dataset_id):
        datasets[dataset_id]['status'] = 'inactive'
        return True
    return False

def activate_dataset(dataset_id):
    if dataset_exists(dataset_id):
        datasets[dataset_id]['status'] = 'active'
        return True
    return False

def increment_version(dataset_id):
    if dataset_exists(dataset_id):
            datasets[dataset_id]['version'] += 1
            return True
    return False

def get_active_datasets():
    new_data = copy.deepcopy(datasets)
    d = []
    for i in new_data:
        if i['value'] == 'active':
            d.append(i)
    return dict(d)