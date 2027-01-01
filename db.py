
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker, declarative_base


def get_db_engine():
    ca_path = r"C:\Users\raisu\OneDrive\Desktop\ai_resume_analyzer\ca.pem"

    connect_args = {
        "ssl": {
            "ca": ca_path,
            "check_hostname": True
        }
    }

    return create_engine(
        URL.create(
            drivername="mysql+pymysql",
            username="2SqwakrZ1YpPDBs.root",
            password="VRmzgFic48PRumzr",
            host="gateway01.ap-northeast-1.prod.aws.tidbcloud.com",
            port=4000,
            database="resume_analyzer"
        ),
        connect_args=connect_args,
        pool_pre_ping=True
    )

engine = get_db_engine()

SessionLocal = sessionmaker(bind=engine)

# This was missing
Base = declarative_base()






# from sqlalchemy import create_engine, URL
# from sqlalchemy.orm import sessionmaker, declarative_base


# def get_db_engine():
#     ca_path = r"C:\Users\raisu\OneDrive\Desktop\ai_resume_analyzer\ca.pem"

#     connect_args = {
#         "ssl": {
#             "ca": ca_path,
#             "check_hostname": True
#         }
#     }

#     return create_engine(
#         URL.create(
#             drivername="mysql+pymysql",
#             username="2SqwakrZ1YpPDBs.root",
#             password="VRmzgFic48PRumzr",
#             host="gateway01.ap-northeast-1.prod.aws.tidbcloud.com",
#             port=4000,
#             database="resume_analyzer"
#         ),
#         connect_args=connect_args,
#         pool_pre_ping=True
#     )

# engine = get_db_engine()

# SessionLocal = sessionmaker(bind=engine)

# # This was missing
# Base = declarative_base()



