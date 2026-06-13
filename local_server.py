from flask import Flask, jsonify
from flask_cors import CORS # Yeh live website ko local PC se baat karne ki ijazat dega
from main import AdminPanelAutomation # Aapki main class

app = Flask(__name__)
CORS(app) # Sabhi websites ko allow karega

@app.route('/run-visual-script', methods=['POST', 'GET'])
def run_script():
    try:
        # Script ko call karna
        test_runner = AdminPanelAutomation()
        
        test_runner.login()
        test_runner.test_projects()
        test_runner.test_students()
        test_runner.test_reviewer()
        test_runner.test_teams()
        test_runner.test_assign_team()
        test_runner.test_package()
        test_runner.test_promocode()
        
        test_runner.teardown()

        return jsonify({"status": "success", "message": "Automation screen par successfully complete ho gayi!"})
    
    except Exception as e:
        return jsonify({"status": "failed", "error": str(e)}), 500

if __name__ == '__main__':
    print("🚀 Local Server Start Ho Gaya Hai! Client port 5000 par sun raha hai...")
    # Yeh app.run client ke PC par background mein chalta rahega
    app.run(host='127.0.0.1', port=5000)