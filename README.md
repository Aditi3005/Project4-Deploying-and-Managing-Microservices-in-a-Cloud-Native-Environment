# Project4   Deploying-and-Managing-Microservices-in-a-Cloud-Native-Environment


Overview
This project demonstrates how a monolithic application can be migrated into a microservices architecture and deployed using Kubernetes best practices.
Each service is containerized using Docker and deployed on a Kubernetes cluster using Minikube.

- Microservices architecture implemented using Docker and Kubernetes
  
- HPA used for autoscaling
  
- Persistent Volume configured for storage  



🎯 Objectives

Set up a Kubernetes cluster using Minikube

Containerize microservices using Docker

Deploy applications using Kubernetes Deployments & Services

Implement autoscaling using HPA

Configure persistent storage using PV & PVC


🛠️ Tools & Technologies

Docker

Kubernetes (Minikube)

kubectl

YAML

GitHub images


📂 Project Structure

Microservices-Project
|
|
├── user-service/
│   ├── Dockerfile

│   └── app files
│
├── product-service/

│   ├── Dockerfile

│   └── app files
│
├── k8s/
│   ├── user-deployment.yaml
│   ├── user-service.yaml
│   ├── product-deployment.yaml
│   ├── product-service.yaml
│   ├── order-deployment.yaml
│   ├── order-service.yaml
│   ├── hpa.yaml
│   ├── pv.yaml
│   └── pvc.yaml
│
└── README.md



⚙️ Step 1: Kubernetes Setup

Installed Minikube:

curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64

sudo install minikube-linux-amd64 /usr/local/bin/minikube

Started cluster:

minikube start

Verified cluster:

kubectl get nodes




<img width="1600" height="854" alt="image" src="https://github.com/user-attachments/assets/c5f0b97c-260d-43d1-9b6c-bec7e8b94ca6" />



Cluster successfully started using Minikube and system pods are running.




🐳 Step 2: Docker & Containerization


Created Dockerfile for each microservice

Built images:

docker build -t user-service .

docker build -t product-service .

Used local Docker images (Minikube)




<img width="1600" height="857" alt="image" src="https://github.com/user-attachments/assets/8c62fc2d-4817-4b59-941e-2a870abb59fc" />



Docker images for user-service and product-service successfully built.




☸️ Step 3: Kubernetes Deployments

Created deployment YAML for each service


Configured:

Replicas

Container image

Ports

Deploy command:

kubectl apply -f k8s/



<img width="1600" height="851" alt="image" src="https://github.com/user-attachments/assets/3c12e803-ac0a-4413-b38e-052c9bcd948f" />



Microservices deployed successfully and pods are in running state.




🌐 Step 4: Services (Networking)


Used:

ClusterIP → internal communication

NodePort → external access

Check services:

kubectl get svc



<img width="1600" height="851" alt="image" src="https://github.com/user-attachments/assets/393143f4-40c1-454b-9bd6-4a7a2160fc51" />


User service exposed using NodePort and accessed via browser.


📈 Step 5: Autoscaling (HPA)

Configured HPA for product-service

Set CPU utilization threshold

Command:

kubectl apply -f hpa.yaml

kubectl get hpa

Generated load using curl loop



<img width="1600" height="861" alt="image" src="https://github.com/user-attachments/assets/1963e7ed-5ee5-4300-bdfe-9b9f89c25ea6" />


Horizontal Pod Autoscaler configured for user-service.



💾 Step 6: Persistent Storage

Created:

Persistent Volume (PV)

Persistent Volume Claim (PVC)

Attached PVC to order-service

Verified:

Data persists after pod restart



<img width="1600" height="417" alt="image" src="https://github.com/user-attachments/assets/3daad87a-0a4d-445c-8a64-a79c484a7970" />


Persistent Volume and Persistent Volume Claim created and bound successfully.



📊 Outputs

✔ Pods running successfully

✔ Services accessible

✔ Autoscaling working

✔ Persistent data storage verified



⚠️ Challenges Faced

Minikube image issue → solved using local image build

Service access issue → fixed NodePort configuration

HPA not scaling → installed metrics-server



✅ Conclusion

Successfully deployed a microservices-based application using Kubernetes with scaling and persistent storage support

