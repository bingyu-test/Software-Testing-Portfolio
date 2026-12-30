#环境隔离配置文件
#from html.parser import charref

ENV = "test"

#不同环境的URL配置
ENV_URLS = {
    "test" : "https://dummyjson.com",
    "prod" : "https://dummyjson.com"
}

#对外提供的统一地址
BASE_URL = ENV_URLS[ENV]

timeout = 30

#数据库配置
DB_CONFIG = {
    "host" : "localhost",
    "user" : "root",
    "password" : "your_password",
    "database" : "test_db",
    "port" : 3306,
    "charset": "utf8mb4",
}
