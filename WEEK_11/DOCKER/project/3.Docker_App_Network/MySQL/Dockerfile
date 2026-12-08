#pull the official MySQL image from the docker hub
FROM mysql:8.0

#set environmet variable for mysql
ENV  MYSQL_ROOT_PASSWORD=demopassword
ENV MYSQL_DATABASE=moviesdb

# copy the initiation script to the docker image
COPY init.sql /docker-entrypoint-initdb.d/

# EXPOSE THE DEFAULT MYSQL PORT 
EXPOSE 3307