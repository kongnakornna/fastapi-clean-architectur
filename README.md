# fastapi-clean-architecture



## Description

This project is an example application using Clean Architecture with the FastApi framework. Clean Architecture is a software design approach that promotes separation of concerns and maintains clean, organized code. FastApi, based on python, is used to implement this architecture and provides a robust framework for developing scalable APIs and web applications.



## How to test this?


1. [Install Docker Compose](https://docs.docker.com/compose/install/)
1. Clone this repository
1. Run all containers with `sudo docker-compose up --build`
1. Stop all containers with `sudo docker-compose down`

## Command
```
cd existing_repo
git remote add origin https://gitlab.com/Matheus4l/fastapi-clean-architecture.git
git branch -M main
git push -uf origin main
```

[post] Crete user
```
 http://localhost:8000/api/users/
```
```
{
  "name": "John Doe3",
  "email": "john.doe@example.com",
  
}

