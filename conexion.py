import pymysql

def conectpymy():
    mypys = pymysql.connect(
        host = 'localhost',
        user = 'root',
        passwd = '',
        db = 'patrulla'
    )
    return mypys