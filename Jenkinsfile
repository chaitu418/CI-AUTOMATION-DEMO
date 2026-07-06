pipeline {

    agent any

    stages {

        stage('Go To Project') {
            steps {
                bat '''
                cd C:\\Users\\manic\\projects\\ci-automation-demo
                python --version
                '''
            }
        }

        stage('Install') {
            steps {
                bat '''
                cd C:\\Users\\manic\\projects\\ci-automation-demo
                pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                bat '''
                cd C:\\Users\\manic\\projects\\ci-automation-demo
                pytest
                '''
            }
        }

    }

}