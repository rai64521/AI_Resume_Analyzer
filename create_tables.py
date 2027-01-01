
from db import engine, Base
from models import User, Reports

try:
    Base.metadata.create_all(bind=engine)

    print("Users table created successfully!")
    print("Reports table created successfully!")

except Exception as e:
    print("Table creation failed!")
    print(e)




# from db import engine, Base
# from models import User, Reports

# try:
#     Base.metadata.create_all(bind=engine)

#     print("Users table created successfully!")
#     print("Reports table created successfully!")

# except Exception as e:
#     print("Table creation failed!")
#     print(e)
