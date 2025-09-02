Structura folderului
C:\Docker
│   app.py
│   requirements.txt
│   Dockerfile
│   .dockerignore


Build Docker Image
In PowerShell:
cd C:\Docker
docker build -t hello-flask:1 .

docker run -d -p 8080:5000 --name hello-flask hello-flask:1


Testează aplicația
curl http://localhost:8080/
curl http://localhost:8080/healthz

În browser:
http://localhost:8080/
 → afișează mesajul Hello World from Flask in Docker!

http://localhost:8080/healthz
 → afișează { "status": "ok" }


Oprire
docker stop hello-flask
docker rm hello-flask
