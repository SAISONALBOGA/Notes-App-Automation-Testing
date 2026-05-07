pipeline {
    agent any

    environment {
        HEADLESS = 'true'
        BASE_URL = 'https://practice.expandtesting.com/notes/app'
        API_BASE_URL = 'https://practice.expandtesting.com/notes/api'
        NOTE_CATEGORY = 'Home'
    }

    stages {
        stage('Checkout Source Code') {
            steps {
                echo 'Checking out source code from repository'
            }
        }

        stage('Install Python and Dependencies') {
            steps {
                bat 'python --version'
                bat 'python -m pip install --upgrade pip'
                bat 'pip install -r requirements.txt'
            }
        }

        stage('Run Parallel Automation Tests') {
            steps {
                bat 'pytest -n 2 -v --html=reports/jenkins_report.html --self-contained-html --alluredir=reports/allure-results'
            }
        }

        stage('Publish Report Info') {
            steps {
                echo 'HTML report generated at reports/jenkins_report.html'
                echo 'Allure results generated at reports/allure-results'
                echo 'Reports, screenshots, and logs are archived as Jenkins artifacts'
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**', allowEmptyArchive: true
        }

        success {
            echo 'Automation pipeline completed successfully'
        }

        failure {
            echo 'Automation pipeline failed. Check reports, screenshots, and logs.'
        }
    }
}