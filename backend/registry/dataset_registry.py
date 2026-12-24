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

def register_dataset(dataset_id,name,description,format):
    if dataset_exists(dataset_id):
        return False
    datasets[dataset_id] = {
        "name" : name,
        "description" : description,
        "format" : format,
        "version" : 1,
        "status" : "active"
    }
    return True

def get_dataset(dataset_id):
    return datasets.get(dataset_id)

def update_dataset(dataset_id,name):
    if not dataset_exists( dataset_id):
        return False
    datasets[dataset_id]["name"] = name
    return True

def list_datasets():
    return dict(datasets)

