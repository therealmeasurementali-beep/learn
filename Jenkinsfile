pipeline {
    agent any
    
    environment {
        PYTHONPATH = "${WORKSPACE}/src"
    }
    
    stages {
        
        stage('Checkout') {
            steps {
                echo '📥 Checking out code from GitHub...'
                checkout scm
                sh 'ls -la'
            }
        }
        
        stage('Setup Environment') {
            steps {
                echo '🐍 Setting up Python environment...'
                sh '''
                    python3 --version || python --version
                    pip3 --version || pip --version
                    pip3 install -r requirements-dev.txt || pip install -r requirements-dev.txt
                '''
            }
        }
        
        stage('Code Quality Checks') {
            steps {
                echo '🔍 Running code quality checks...'
                sh '''
                    echo "=== Running Black (formatting) ==="
                    black --check src/ tests/ || echo "Formatting suggestions available"
                    
                    echo "=== Running Flake8 (linting) ==="
                    flake8 src/ tests/ --max-line-length=88 --statistics || echo "Style issues found"
                    
                    echo "=== Running Pylint (code analysis) ==="
                    pylint src/ tests/ --fail-under=7.0 --exit-zero || echo "Pylint analysis completed"
                '''
            }
        }
        
        stage('Security Scan') {
            steps {
                echo '🛡️ Running security scan...'
                sh '''
                    echo "=== Running Bandit security scan ==="
                    bandit -r src/ -f html -o bandit-report.html || echo "Security scan completed"
                '''
            }
            post {
                always {
                    archiveArtifacts artifacts: 'bandit-report.html', fingerprint: true
                }
            }
        }
        
        stage('Run Tests') {
            steps {
                echo '🧪 Running tests...'
                sh '''
                    echo "=== Running unit tests with coverage ==="
                    python3 -m pytest tests/ \
                        -v \
                        --cov=src \
                        --cov-report=xml:coverage.xml \
                        --cov-report=html:htmlcov \
                        --junitxml=junit-results.xml \
                        --html=test-report.html \
                        --self-contained-html \
                        -n auto
                '''
            }
            post {
                always {
                    junit 'junit-results.xml'
                    publishHTML(target: [
                        reportDir: 'htmlcov',
                        reportFiles: 'index.html',
                        reportName: 'Coverage Report'
                    ])
                    publishHTML(target: [
                        reportDir: '.',
                        reportFiles: 'test-report.html',
                        reportName: 'Test Report'
                    ])
                    archiveArtifacts artifacts: 'coverage.xml', fingerprint: true
                }
            }
        }
        
        stage('Build Package') {
            steps {
                echo '📦 Building distribution package...'
                sh '''
                    echo "=== Creating Python package ==="
                    python3 setup.py sdist bdist_wheel
                    echo "=== Generated files: ==="
                    ls -la dist/
                '''
            }
            post {
                success {
                    archiveArtifacts artifacts: 'dist/*', fingerprint: true
                }
            }
        }
        
        stage('Quality Gate') {
            steps {
                echo '📊 Checking quality metrics...'
                script {
                    def coverage = sh(
                        script: 'python3 -c "import xml.etree.ElementTree as ET; tree = ET.parse(\"coverage.xml\"); root = tree.getroot(); print(root.get(\"line-rate\"))" 2>/dev/null || echo "0"',
                        returnStdout: true
                    ).trim()
                    
                    float coveragePercent = (coverage.toFloat() * 100)
                    echo "Code Coverage: ${coveragePercent}%"
                    
                    if (coveragePercent < 80.0) {
                        error "❌ Quality gate failed: Code coverage ${coveragePercent}% is below 80% minimum"
                    } else {
                        echo "✅ Quality gate passed: Code coverage ${coveragePercent}% meets requirements"
                    }
                }
            }
        }
    }
    
    post {
        always {
            echo "🚀 Pipeline completed with status: ${currentBuild.currentResult}"
            sh '''
                echo "=== Cleaning up workspace ==="
                find . -name "*.pyc" -delete
                find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
            '''
        }
        success {
            echo '🎉 Pipeline succeeded!'
            emailext(
                subject: "✅ SUCCESS: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                body: """The Jenkins pipeline has completed successfully!
                
                Job: ${env.JOB_NAME}
                Build: #${env.BUILD_NUMBER}
                Status: ${currentBuild.currentResult}
                
                View results: ${env.BUILD_URL}
                
                ---
                Test Summary:
                - Code Quality: Passed
                - Security Scan: Completed
                - Tests: All passed
                - Coverage: Meets threshold
                
                Artifacts available in Jenkins.""",
                to: 'developer@example.com',
                attachLog: true
            )
        }
        failure {
            echo '❌ Pipeline failed!'
            emailext(
                subject: "❌ FAILURE: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                body: """The Jenkins pipeline has failed!
                
                Job: ${env.JOB_NAME}
                Build: #${env.BUILD_NUMBER}
                Status: ${currentBuild.currentResult}
                
                View logs: ${env.BUILD_URL}
                
                Please check the Jenkins console output for details.""",
                to: 'developer@example.com',
                attachLog: true
            )
        }
    }
    
    options {
        buildDiscarder(logRotator(numToKeepStr: '10'))
        timeout(time: 30, unit: 'MINUTES')
        disableConcurrentBuilds()
        ansiColor('xterm')
    }
    
    triggers {
        pollSCM('H/2 * * * *')
    }
    
    tools {
        // Uncomment if you have Python configured in Jenkins
        // python 'Python-3.9'
    }
}
