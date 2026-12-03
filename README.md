# Student Management System using Docker and Kubernetes

## Project idea
A simple student management system with:
- Add student
- View students
- Search student
- Delete student

## Architecture
Users -> Kubernetes Service -> Flask Application -> Pods -> Database

## Steps
1. Build the Flask application.
2. Create SQLite database.
3. Create Dockerfile.
4. Build Docker image.
5. Run the application with Docker.
6. Create Kubernetes Deployment.
7. Create Kubernetes Service.
8. Run multiple Pods.
9. Test Scaling.
10. Test Self-Healing.

## Important note about SQLite
This project uses SQLite to keep the coursework simple. With multiple Kubernetes Pods, SQLite inside each container is not a shared database. For a production multi-Pod system, use a persistent/shared database such as PostgreSQL or MySQL. For the assignment demo, the application and Kubernetes scaling/self-healing concepts are demonstrated.
