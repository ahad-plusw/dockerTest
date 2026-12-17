pipeline {
    agent any

    environment {
        REPO_URL = 'https://github.com/ahad-plusw/dockerTest.git'
        APP_PORT = '5000'   // 8080 is used by Jenkins itself
    }

    stages {
        stage('Clone') {
            steps {
                git url: env.REPO_URL, branch: 'main'
            }
        }

        stage('Install') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run') {
            steps {
                sh '''
                    # Stop the app from the previous build, if any
                    pkill -f "gunicorn.*:${APP_PORT}" || true

                    # dontKillMe keeps the app alive after the build finishes
                    JENKINS_NODE_COOKIE=dontKillMe nohup .venv/bin/gunicorn -b 0.0.0.0:${APP_PORT} app:app > app.log 2>&1 &

                    sleep 3
                    curl -f http://localhost:${APP_PORT}/health
                '''
            }
        }
    }
}
