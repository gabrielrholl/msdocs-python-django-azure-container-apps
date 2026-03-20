# msdocs-python-django-azure-container-apps

This is a fork of the Microsoft documentation's sample Python Django web app deployment to Azure project. I have made some changes to my liking to fill in gaps and point out connections to the documentation. It is a simple restaurant review application built with the [Django](https://www.djangoproject.com/) framework. The original app stores application data in PostgreSQL, but the docs (and the original version of these repo) specify MongoDB; therefore an effort was spent better integrating MongoDB. Additionally, environment variables define the connection info.

## Part 1 (Overview: Containerized Python web app on Azure with MongoDB): 
https://learn.microsoft.com/en-us/azure/developer/python/tutorial-containerize-deploy-python-web-app-azure-01

## Part 2 (Build and run a containerized Python web app locally): 
https://learn.microsoft.com/en-us/azure/developer/python/tutorial-containerize-deploy-python-web-app-azure-02

### Local MongoDB
- Setting up a TLS-enabled local MongoDB instance can be done following this article: https://www.mongodb.com/docs/manual/tutorial/develop-mongodb-locally-with-tls/#std-label-develop-mongodb-locally-with-tls

### Environment Variables

- To run the web app locally in a virtual environment, define an *.env* file with environment settings. There's a sample file in .env.example you can use to get started.
- Fill in a secret value for `SECRET_KEY`. You can use this command to generate an appropriate value for your product deployment:
  ```shell
  python -c 'import secrets; print(secrets.token_hex())'
  ```
- For this local scenario, set REMOTE_POSTGRESQL=1 and other environment variables in a *.env* file to point to a PostgreSQL server instance in Azure.

### Virtual Environment

- Create the virtual environment: `python3 -m venv venv`
- Run the virtual environment: `source venv/bin/activate`
- Install the pip requirements: `pip3 install -r requirements.txt`
- Deactivate the virtual environment: `deactivate`

### MongoDB Migration
- Migrate the Django models to MongoDB:
```
python3 manage.py migrate
```

### Local Django Webserver
- Run the Django test webserver:
```
python3 manage.py runserver
```

### Build Container Image

```
podman build --file "Dockerfile" --tag "django-azure-tutorial:latest" .
```

### Run Container Locally
```
podman run --rm -it \
  --publish "8000:8000" \
  --env-file .env \
  django-azure-tutorial:latest
```

## Part 3 (Build a containerized Python web app in Azure): 
https://learn.microsoft.com/en-us/azure/developer/python/tutorial-containerize-deploy-python-web-app-azure-03

## Part 4 (Deploy a containerized Python app to App Service): 
https://learn.microsoft.com/en-us/azure/developer/python/tutorial-containerize-deploy-python-web-app-azure-04

### Part 4.1 (Tutorial: Learn overview concepts for deploying a Python web app on Azure Container Apps)
https://learn.microsoft.com/en-us/azure/developer/python/tutorial-deploy-python-web-app-azure-container-apps-01

### Part 4.2 (Tutorial: Build and deploy a Python web app with Azure Container Apps and PostgreSQL)
https://learn.microsoft.com/en-us/azure/developer/python/tutorial-deploy-python-web-app-azure-container-apps-02
- Run Deploy Script:
```
# dotenv lets us use .env file values

dotenv ./create_resources.sh 
```

- SSH into container app:
```
az containerapp exec --resource-group <AZ_RESOURCE_GROUP> --name python-container-app --command /bin/bash
```

- Run DB Migrate:
```
python3 manage.py migrate
```

### Part 4.3 (Tutorial: Configure continuous deployment for a Python web app in Azure Container Apps)
https://learn.microsoft.com/en-us/azure/developer/python/tutorial-deploy-python-web-app-azure-container-apps-03

## Part 5 (Containerize tutorial cleanup and next steps): https://learn.microsoft.com/en-us/azure/developer/python/tutorial-containerize-deploy-python-web-app-azure-05

- Run Cleanup Script _(You might just want to delete the resource group in the web UI)_:
```
./delete_resources.sh
```

## Deploying to Azure Container Apps

The steps to do this are covered more completely in the tutorial [Deploy a Python web app on Azure Container Apps with GitHub Actions](https://learn.microsoft.com/azure/developer/python/tutorial-deploy-python-web-app-azure-container-apps-01). Briefly, here are the steps:

1. Fork and then clone locally.
1. Create an Azure Container Registry.
1. Build a container image from the repo.
1. Create an Azure Database for PostgreSQL Flexible Server instance.
1. Make your Azure user account a Microsoft Entra administrator on the server.
1. Create a database on the server.
1. Create a user-assigned managed identity.
1. Add the managed identity as a ROLE on the PostgreSQL server.
1. Assign the managed identity PostgreSQL permissions on the database.
1. Deploy the web app container to Azure Container Apps.
1. Migrate and create database schema by connecting to the container app and issuing the `python manage.py migrate` command.
1. Configure continuous deployment.

See the [create_resources.sh](./create_resources.sh) Bash script for automating the creation of these steps. For best results, run the script in Azure Cloud Shell.

## MongoDB

To enable MongoDB functionality, I've merged in the relevant portions of the mongodb starter project: https://www.mongodb.com/docs/languages/python/django-mongodb/current/get-started/. This is especially in mongo_migrations, in settings.py file changes, and in the apps.py file of azureproject.

This is the official reference for the django-mongodb-backend library we're using: https://django-mongodb-backend.readthedocs.io/en/latest/

## Azure Blob Service

Since we're probably going to be setting up an Azure Blob Service account for static storage, you'll want to keep note of https://django-storages.readthedocs.io/en/latest/backends/azure.html for emulation needs and https://github.com/Azure-Samples/msdocs-django-web-app-managed-identity to setup the identity service. This is also useful on how the azureite emulator is installed: https://learn.microsoft.com/en-us/azure/storage/common/storage-install-azurite?tabs=npm%2Cblob-storage

## Additional Notes

* This repo was created to be built to a Docker image and run as a container instance in [Azure Container Apps](https://azure.microsoft.com/services/container-apps/). 

* You can deploy the code (not a container) to App Service. For guidance on how to deploy code, see [Quickstart: Deploy a Python (Django or Flask) web app to Azure App Service](https://docs.microsoft.com/azure/app-service/quickstart-python) and [Overview: Deploy a Python web app to Azure with managed identity](https://docs.microsoft.com/azure/developer/python/tutorial-python-managed-identity-01).

* A Flask sample application with similar functionality is at https://github.com/Azure-Samples/msdocs-python-flask-azure-container-apps.

## Requirements

The [requirements.txt](./requirements.txt) has the following packages:

| Package | Description |
| ------- | ----------- |
| [Django](https://pypi.org/project/Django/) | Web application framework. |
| [pyscopg2-binary](https://pypi.org/project/psycopg-binary/) | PostgreSQL database adapter for Python. |
| [gunicorn](https://pypi.org/project/gunicorn/) | WSGI HTTP Server for UNIX. Required for running containers in [VS Code](https://code.visualstudio.com/docs/containers/quickstart-python#_gunicorn-modifications-for-djangoflask-apps).|
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Read key-value pairs from .env file and set them as environment variables. In this sample app, environment variables describe how to connect to the database and storage resources. Because managed identity is used no sensitive information is included in environment variables. <br><br> This package is used in the [manage.py](./manage.py) file to load environment variables. |
| [requests](https://pypi.org/project/requests/) | Python HTTP for Humans. |
| [whitenoise](https://pypi.org/project/whitenoise/) | Static file serving for WSGI applications, used in the deployed app. <br><br> This package is used in the [azureproject/production.py](./azureproject/production.py) file, which configures production settings. |
| [django-mongodb-backend](https://pypi.org/project/django-mongodb-backend/) | Django MongoDB Backend is a Django database backend that uses PyMongo to connect to MongoDB. |
