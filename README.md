# Full CRUD with FastAPI & Alembic

This repository implements a robust REST API backend using **FastAPI**, **SQLAlchemy**, and **Alembic** for database migrations. It serves as a complete example of handling **CRUD** (Create, Read, Update, Delete) operations in a modern Python web application.

## 🚀 Features

- **FastAPI**: High-performance, easy-to-learn framework for building APIs.
- **SQLAlchemy**: Full-featured ORM for database interaction.
- **Alembic**: Lightweight database migration tool for usage with SQLAlchemy.
- **Pydantic**: Data validation and settings management using Python type hinting.
- **CRUD Operations**: Fully implemented endpoints for creating, reading, updating, and deleting records.
- **Swagger UI**: Automatic interactive API documentation.

## 🛠️ Tech Stack

- **Language**: Python 3.x
- **Framework**: FastAPI
- **Server**: Uvicorn
- **Database**: MySQL with SQLServer
- **Migration**: Alembic
- **ORM**: SQLAlchemy

## 📂 Project Structure

*(Update this structure if your file organization differs slightly)*

```text
full_crud_with_fastapi_alembic/
├── app/                          # Source code for the application
│   ├── models                    # Database models (SQLAlchemy)
          |_ employee             # Employee model define here
│   ├── schemas.py                # Pydantic schemas (Request/Response models)
          |_ employee_schema.py   # employee schema define here
│   ├── config                    # Environment configurations
          |_ settings.py          # define configuration settings in here
│   ├── controller                # CRUD operation logic
          |_ employee_router.py   # employee endpoints handle in here
│   ├── service                   # CRUD operation logic
          |_ employee_service.py  # employee business logics for CRUD handle in here
│   └── db                        # Database connection configuration dir
         |_ base.py               # all models import to this files work as base collection of all models
         |_ session.py            # all db configuration in this file including Base class, SessionLocal etc.
├── main.py                       # main python file app module inside it .
├── requirement.txt               # Python dependencies
└── README.md                     # Project documentation
```

## Gettings Started

### 1. Clone the project
```
git clone https://github.com/KavishkaSasindu/full_crud_with_fastapi_alembic.git
cd full_crud_with_fastapi_alembic
```

### 2. create virtual environment
```
for windows
python -m venv venv
venv\Scripts\activate

for macos/linux
python3 -m venv venv
source venv/bin/activate
```

### 3. install dependencies
```
pip install -r requirement.txt
```

### 4 create .env file in root directory (already installed the python-dotenv)
```
inside it add below env varibales.based on your chooice you can change those

* if your change those you must change the config directory sesstings.py 

DB_USERNAME=<your db username>
DB_PASSWORD=<your db password>
DB_NAME=<your db name>
```

#### 5. alembic configuration (already installed alembic in to your project)

in your root type and hit enter below command
```
alembic init alembic   (create alembic.ini file in root directory)
```

then in alembic.ini leave as empty below field
```
sqlalchemy.url = <leave as empty>
```

then in root it create alembic directory.
inside alembic dir it has env.py. 
look well
  - importings,
  - database_url
  - ```
     url = config.get_main_option("sqlalchemy.url",databse_url)  #this is in offline functio
    ```
  - ```
    connectable = create_engine(
        databse_url,
        poolclass=pool.NullPool,       #this is in online function
    )
    ```
below code is example for the whole env.py file for this project
  
```
from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context
from sqlalchemy import create_engine
from app.db.session import Base, get_db
from app.config.settings import settings
import app.db.base

databse_url = settings.db_url()
# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# from myapp import mymodel
# target_metadata = mymodel.Base.metadata
target_metadata = Base.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url",databse_url)
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = create_engine(
        databse_url,
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
```

### 6. After this configurtion all done and run the api
```
uvicorn main:app --reload
```

### 7. Access via postman
```
http://localhost:8000/employee/       --> get all employee
http://localhost:8000/employee/       --> post(create) employee
http://localhost:8000/employee/{id}   --> update employee by id 
http://localhost:8000/employee/{id}   --> delete employee by id

