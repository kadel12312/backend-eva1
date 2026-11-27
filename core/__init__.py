# PyMySQL se registra como reemplazo de mysqlclient (MySQLdb),
# para que Django pueda conectarse a MariaDB sin compilar drivers en C.
import pymysql

pymysql.install_as_MySQLdb()
