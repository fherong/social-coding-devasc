pipeline {
    agent any

    environment {
        WEBEX_TOKEN   = credentials('webex-bot-token')
        WEBEX_ROOM_ID = credentials('webex-room-id')
        NETCONF_CREDS = credentials('netconf-creds')
        NETCONF_MOCK  = 'true'
    }

    stages {
        stage('Checkout & Metadata') {
            steps {
                checkout scm
                script {
                    env.COMMIT_AUTHOR = sh(script: "git log -1 --pretty=format:'%an'", returnStdout: true).trim()
                    env.COMMIT_MSG    = sh(script: "git log -1 --pretty=format:'%s'", returnStdout: true).trim()
                }
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m pip install --upgrade pip && python3 -m pip install --user -r requirements.txt'
            }
        }

        stage('Run API Tests') {
            steps {
                sh 'python3 -m pytest -v'
            }
        }

        stage('NETCONF Verification') {
            steps {
                sh '''
                    export NETCONF_USER="${NETCONF_CREDS_USR}"
                    export NETCONF_PASS="${NETCONF_CREDS_PSW}"
                    python3 netconf_check.py
                '''
            }
        }
    }

    post {
        success {
            sh 'python3 notify_webex.py SUCCESS'
        }
        failure {
            sh 'python3 notify_webex.py FAILED'
        }
    }
}
