pipeline {
    agent any

    triggers {
        githubPush()   // start a build when GitHub's webhook reports a push
    }

    environment {
        REPO_URL   = 'https://github.com/ahad-plusw/dockerTest.git'
        IMAGE      = 'flask-app'
        CONTAINER  = 'flask-app'
        APP_PORT   = '5000'   // 8080 is used by Jenkins itself
    }

    stages {
        stage('Clone') {
            steps {
                git url: env.REPO_URL, branch: 'main'
            }
        }

        stage('Build image') {
            steps {
                sh 'docker build -f Dockerfile.multi -t ${IMAGE}:latest .'
            }
        }

        stage('Run container') {
            steps {
                sh '''
                    # Replace the container from the previous build, if any
                    docker rm -f ${CONTAINER} || true

                    docker run -d --name ${CONTAINER} --restart unless-stopped \
                        -p ${APP_PORT}:5000 ${IMAGE}:latest
                '''
            }
        }

        stage('Health check') {
            steps {
                sh '''
                    for i in $(seq 1 10); do
                        curl -fs http://localhost:${APP_PORT}/health && exit 0
                        sleep 2
                    done
                    echo "App did not start:"; docker logs ${CONTAINER}; exit 1
                '''
            }
        }
    }

    post {
        success {
            // Remove old, untagged images so the disk doesn't fill up
            sh 'docker image prune -f'
        }
    }
}
