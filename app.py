import os
import time
from flask import Flask, request, jsonify, render_template_string

# --- 1. Initialize Flask App ---
app = Flask(__name__)

print("--- THIS IS A DEBUG VERSION ---")
print("Model loading has been SKIPPED for this test.")

# --- 3. Define the Upgraded HTML Frontend ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sentiment Analyzer (DEBUG MODE)</title>
    <!-- Load Tailwind CSS from CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        /* Simple loading spinner */
        .spinner {
            border: 4px solid rgba(0, 0, 0, .1);
            width: 36px;
            height: 36px;
            border-radius: 50%;
            border-left-color: #4f46e5; /* Indigo color */
            animation: spin 1s ease infinite;
        }
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
    </style>
</head>
<body class="bg-gradient-to-br from-blue-100 via-purple-100 to-pink-100 font-sans antialiased">
    <div class="container mx-auto p-4 min-h-screen flex flex-col items-center justify-center">

        <div class="bg-white/70 backdrop-blur-lg shadow-2xl rounded-2xl w-full max-w-2xl p-6 md:p-10">
            <!-- Header -->
            <div class="flex items-center justify-center space-x-3 mb-4">
                <!-- Simple SVG Icon -->
                <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-indigo-600">
                    <path d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2Z" />
                    <path d="M8 14s1.5 2 4 2 4-2 4-2" />
                    <path d="M9 9h.01" />
                    <path d="M15 9h.01" />
                </svg>
                <h1 class="text-3xl md:text-4xl font-bold text-gray-900 text-center">
                    Sentiment Analyzer
                </h1>
            </div>
            <p class="text-gray-600 text-center mb-8">
                Enter any text below to classify its sentiment as Positive or Negative.
            </p>

            <!-- Input Form -->
            <form id="sentiment-form" class="space-y-5">
                <textarea id="text-input"
                    class="w-full h-40 p-4 bg-white/50 border border-gray-300 rounded-lg shadow-sm focus:ring-2 focus:ring-indigo-500 focus:outline-none transition-all duration-300 ease-in-out"
                    placeholder="e.g., 'This movie was fantastic! The acting was superb.'"></textarea>
                
                <button type="submit" id="analyze-button"
                    class="w-full bg-gradient-to-r from-blue-600 to-indigo-700 text-white font-semibold py-3 px-6 rounded-lg shadow-lg hover:shadow-xl hover:scale-105 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 transition-all duration-300 ease-in-out flex items-center justify-center space-x-2">
                    <span>Analyze Sentiment</span>
                    <div id="loading-spinner" class="spinner hidden"></div>
                </button>
            </form>

            <!-- Results Section -->
            <div id="results" class="mt-8 hidden">
                <h2 class="text-2xl font-semibold text-gray-800 mb-4">Analysis Result:</h2>
                <div id="result-card" class="rounded-lg p-6 shadow-inner">
                    <!-- Dynamic content will go here -->
                </div>
            </div>
            
            <!-- Error Section -->
            <div id="error" class="mt-6 hidden">
                <div class="bg-red-100 border-l-4 border-red-500 text-red-700 px-4 py-3 rounded-lg" role="alert">
                    <strong class="font-bold">Error:</strong>
                    <span id="error-message" class="block sm:inline">Something went wrong.</span>
                </div>
            </div>
        </div>
        
        <footer class="text-center text-gray-600 mt-8">
            Powered by Flask & Scikit-learn
        </footer>

    </div>

    <!-- JavaScript for API call -->
    <script>
        const form = document.getElementById('sentiment-form');
        const textInput = document.getElementById('text-input');
        const analyzeButton = document.getElementById('analyze-button');
        const buttonText = analyzeButton.querySelector('span');
        const loadingSpinner = document.getElementById('loading-spinner');
        const resultsDiv = document.getElementById('results');
        const resultCard = document.getElementById('result-card');
        const errorDiv = document.getElementById('error');
        const errorMessage = document.getElementById('error-message');

        form.addEventListener('submit', async (e) => {
            e.preventDefault();
            const text = textInput.value.trim();

            if (!text) {
                showError("Please enter some text to analyze.");
                return;
            }

            // Show loading state
            setLoading(true);

            try {
                // Call our Flask API endpoint
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ text: text }),
                });

                if (!response.ok) {
                    // This will catch server errors (like 500)
                    throw new Error(`Server returned an error: ${response.status} ${response.statusText}`);
                }

                const data = await response.json();
                
                //
                // !!!!! THIS WAS THE BUG. It is now FIXED. !!!!!
                //
                if (data.error) {
                    // This will catch errors sent from our Python code
                    throw new Error(data.error);
                }
                
                displayResults(data);

            } catch (err) {
                // Log the full error to the browser console for debugging
                console.error("Analysis Error:", err);
                showError(err.message || "An unknown network error occurred.");
            } finally {
                // Hide loading state
                setLoading(false);
            }
        });

        function setLoading(isLoading) {
            if (isLoading) {
                analyzeButton.disabled = true;
                buttonText.textContent = 'Analyzing...';
                loadingSpinner.classList.remove('hidden');
                resultsDiv.classList.add('hidden');
                errorDiv.classList.add('hidden');
            } else {
                analyzeButton.disabled = false;
                buttonText.textContent = 'Analyze Sentiment';
                loadingSpinner.classList.add('hidden');
            }
        }

        function displayResults(data) {
            resultsDiv.classList.remove('hidden');
            errorDiv.classList.add('hidden');
            
            const sentiment = data.sentiment; // 'pos' or 'neg'
            const confidence = (data.confidence * 100).toFixed(1);

            let bgColor, emoji, sentimentText, textColor, emojiBg;

            if (sentiment === 'pos') {
                bgColor = 'bg-green-100';
                textColor = 'text-green-900';
                emojiBg = 'bg-green-200';
                emoji = '😊';
                sentimentText = 'Positive';
            } else {
                bgColor = 'bg-red-100';
                textColor = 'text-red-900';
                emojiBg = 'bg-red-200';
                emoji = '😞';
                sentimentText = 'Negative';
            }

            resultCard.className = \`rounded-lg p-6 shadow-inner ${bgColor} ${textColor}\`;
            resultCard.innerHTML = \`
                <div class="flex items-center space-x-4">
                    <span class="text-5xl p-3 rounded-full \${emojiBg}">\${emoji}</span>
                    <div>
                        <p class="text-3xl font-bold">\${sentimentText}</p>
                        <p class="text-lg">Confidence: <strong>\${confidence}%</strong></p>
                    </div>
                </div>
            \`;
        }

        function showError(message) {
            errorDiv.classList.remove('hidden');
            resultsDiv.classList.add('hidden');
            errorMessage.textContent = message;
        }
    </script>
</body>
</html>
"""

# --- 4. Define Flask Routes ---

@app.route('/')
def home():
    """Serves the main HTML page."""
    return render_template_string(HTML_TEMPLATE)

@app.route('/analyze', methods=['POST'])
def analyze_sentiment():
    """
    API endpoint to analyze text.
    --- THIS IS A DEBUG VERSION ---
    """
    print("\n[DEBUG] '/analyze' route was hit successfully.")
    
    try:
        data = request.get_json()
        if not data or 'text' not in data:
            print("[DEBUG] ERROR: No 'text' field provided.")
            return jsonify({'error': 'No "text" field provided in JSON body.'}), 400

        text = data['text']
        if not text.strip():
             print("[DEBUG] ERROR: Text was empty.")
             return jsonify({'error': 'Text cannot be empty.'}), 400
        
        print(f"[DEBUG] Received text: '{text}'")
        
        # --- SIMPLE TEST LOGIC (NO MODEL) ---
        # We will just pretend to think for 1 second
        time.sleep(1) 
        
        # Logic: Even length = Positive, Odd length = Negative
        if len(text) % 2 == 0:
            sentiment = 'pos'
            confidence = 0.98 # Made up number
        else:
            sentiment = 'neg'
            confidence = 0.95 # Made up number
            
        print(f"[DEBUG] Sending fake sentiment: '{sentiment}'")

        return jsonify({
            'sentiment': sentiment,
            'confidence': confidence
        })
        # --- END OF TEST LOGIC ---

    except Exception as e:
        print(f"[DEBUG] An unexpected error happened: {e}")
        # Send a clear error back to the frontend
        return jsonify({'error': f'Server error: {str(e)}'}), 500

# --- 5. Run the App ---
if __name__ == '__main__':
    # Get port from environment variable or default to 5000 (Render compatible)
    port = int(os.environ.get('PORT', 5000))
    # Run on 0.0.0.0 to be accessible externally (Render requirement)
    # Set debug=True so you can see errors
    app.run(host='0.0.0.0', port=port, debug=True)