<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kayblezzy2 Airdrop Bot</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .telegram-container {
            width: 100%;
            max-width: 400px;
            background-color: #fff;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
        }
        
        .telegram-header {
            background: linear-gradient(90deg, #0088cc 0%, #00a2ff 100%);
            color: white;
            padding: 20px;
            display: flex;
            align-items: center;
            gap: 15px;
        }
        
        .telegram-header img {
            width: 50px;
            height: 50px;
            border-radius: 50%;
            border: 2px solid white;
        }
        
        .telegram-header h1 {
            font-size: 20px;
            font-weight: 600;
        }
        
        .telegram-body {
            padding: 20px;
            background-color: #e6ebf5;
            min-height: 400px;
            display: flex;
            flex-direction: column;
            gap: 15px;
            max-height: 500px;
            overflow-y: auto;
        }
        
        .message {
            max-width: 80%;
            padding: 12px 16px;
            border-radius: 18px;
            line-height: 1.4;
            position: relative;
            animation: fadeIn 0.3s ease;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .bot-message {
            align-self: flex-start;
            background-color: #fff;
            border-bottom-left-radius: 4px;
        }
        
        .user-message {
            align-self: flex-end;
            background-color: #e1f7cb;
            border-bottom-right-radius: 4px;
        }
        
        .task-container {
            background-color: #fff;
            border-radius: 12px;
            padding: 15px;
            margin: 10px 0;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        
        .task-item {
            display: flex;
            align-items: center;
            margin: 12px 0;
        }
        
        .task-checkbox {
            width: 20px;
            height: 20px;
            margin-right: 10px;
            accent-color: #0088cc;
        }
        
        .task-label {
            font-size: 16px;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        
        .completed {
            color: #0088cc;
        }
        
        .wallet-input {
            width: 100%;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 8px;
            font-size: 16px;
            margin: 10px 0;
        }
        
        .submit-btn {
            background: linear-gradient(90deg, #0088cc 0%, #00a2ff 100%);
            color: white;
            border: none;
            padding: 12px 20px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            margin-top: 10px;
            width: 100%;
        }
        
        .submit-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
        }
        
        .submit-btn:disabled {
            background: #ccc;
            cursor: not-allowed;
            transform: none;
            box-shadow: none;
        }
        
        .success-message {
            text-align: center;
            padding: 20px;
            background: linear-gradient(135deg, #4cd964 0%, #2ecc71 100%);
            color: white;
            border-radius: 12px;
            margin: 20px 0;
            animation: pulse 1.5s infinite;
        }
        
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.02); }
            100% { transform: scale(1); }
        }
        
        .sol-icon {
            font-size: 24px;
            margin: 0 5px;
            color: #00f2fe;
        }
        
        .telegram-footer {
            padding: 15px;
            background-color: #f0f0f0;
            text-align: center;
            font-size: 14px;
            color: #777;
            display: flex;
            justify-content: center;
            gap: 15px;
        }
        
        .social-link {
            color: #0088cc;
            text-decoration: none;
            display: flex;
            align-items: center;
            gap: 5px;
        }
        
        .social-link:hover {
            text-decoration: underline;
        }
        
        .loading {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(255,255,255,.3);
            border-radius: 50%;
            border-top-color: #fff;
            animation: spin 1s ease-in-out infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        .token-info {
            font-size: 12px;
            color: #999;
            margin-top: 5px;
            word-break: break-all;
        }
    </style>
</head>
<body>
    <div class="telegram-container">
        <div class="telegram-header">
            <img src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0id2hpdGUiIHdpZHRoPSI0MCIgaGVpZ2h0PSI0MCI+PHBhdGggZD0iTTEyIDBDNS4zNzMgMCAwIDUuMzczIDAgMTJzNS4zNzMgMTIgMTIgMTIgMTItNS4zNzMgMTItMTJTMTguNjI3IDAgMTIgMHptNS44OTQgOC4yMjFsLTYuMTUxIDIuNjktNi4xNTIgMi42OWExLjAyNCAxLjAyNCAwIDAgMS0xLjI2Mi0uMzkyIDEuMDIzIDEuMDIzIDAgMCAxIC4yMzEtMS4zODFsMi41LTEuOTU5IDMuODUtMS4yMTIgNi4wMjEtMi41NTFhLjg5Ni44OTYgMCAwIDEgMS4xNC41MzRsMS4wNzMgMy4wNzJjLjE2Ni41NzYtLjAzNiAxLjEtLjQ1OCAxLjM0bC0xLjgzMyAxLjA3OC0xLjgzNCAxLjA3OGMtLjQyMi4yNC0xLjA5OC4yNC0xLjUyIDBsLTEuMDI0LS41ODlhLjc0Mi43NDIgMCAwIDAtLjc1NiAwbC0uNjI1LjM1NmEuODUuODUgMCAwIDAgMCAxLjQ0bC40MjUuMjQ3Yy4yODIuMTY0LjYxNi4yNDUuOTUuMjQ1LjMzNCAwIC42NjgtLjA4MS45NS0uMjQ1bDIuNS0xLjQ1OCAzLjI1LTEuODkxYy40MjItLjI0MS41ODgtLjc2NS40MjItMS4zNDF6Ii8+PC9zdmc+" alt="Bot Icon">
            <div>
                <h1>Kayblezzy2 Airdrop Bot</h1>
                <div class="token-info">Token: 8183994586:AAHtbEpyGLA8x0vrs56K2xGcS6EFlmuCSWo</div>
            </div>
        </div>
        
        <div class="telegram-body">
            <div class="message bot-message">
                Hello! Welcome to the Kayblezzy2 Airdrop Bot! 🎉
            </div>
            
            <div class="message bot-message">
                To qualify for the airdrop, complete these tasks:
            </div>
            
            <div class="task-container">
                <div class="task-item">
                    <input type="checkbox" id="task1" class="task-checkbox">
                    <label for="task1" class="task-label">
                        <i class="fab fa-telegram"></i> Join Telegram Channel
                    </label>
                </div>
                
                <div class="task-item">
                    <input type="checkbox" id="task2" class="task-checkbox">
                    <label for="task2" class="task-label">
                        <i class="fab fa-telegram"></i> Join Telegram Group
                    </label>
                </div>
                
                <div class="task-item">
                    <input type="checkbox" id="task3" class="task-checkbox">
                    <label for="task3" class="task-label">
                        <i class="fab fa-twitter"></i> Follow Twitter Account
                    </label>
                </div>
                
                <div class="task-item">
                    <input type="checkbox" id="task4" class="task-checkbox">
                    <label for="task4" class="task-label">
                        <i class="fas fa-wallet"></i> Submit SOL Wallet Address
                    </label>
                </div>
            </div>
            
            <div class="message bot-message">
                Please enter your SOL wallet address:
            </div>
            
            <input type="text" class="wallet-input" placeholder="Enter your Solana wallet address" id="walletInput">
            
            <button class="submit-btn" id="submitBtn">Submit Tasks</button>
            
            <div id="successMessage" class="success-message" style="display: none;">
                <h2>🎉 Congratulations! 🎉</h2>
                <p>You've passed the Kayblezzy2 Airdrop call!</p>
                <p>100 <span class="sol-icon">◎</span> SOL is on its way to your address!</p>
                <p>Well done, hope you didn't cheat the system!</p>
            </div>
        </div>
        
        <div class="telegram-footer">
            <a href="https://t.me/hausyhastrup" class="social-link" target="_blank">
                <i class="fab fa-telegram"></i> Telegram Channel
            </a>
            <a href="#" class="social-link">
                <i class="fab fa-twitter"></i> Twitter
            </a>
        </div>
    </div>

    <script>
        document.addEventListener('DOMContentLoaded', function() {
            const checkboxes = document.querySelectorAll('.task-checkbox');
            const walletInput = document.getElementById('walletInput');
            const submitBtn = document.getElementById('submitBtn');
            const successMessage = document.getElementById('successMessage');
            
            // Simulate bot messages with delay
            setTimeout(() => {
                const messageDiv = document.createElement('div');
                messageDiv.className = 'message bot-message';
                messageDiv.innerHTML = "Join my Telegram channel: <a href='https://t.me/hausyhastrup' target='_blank'>@hausyhastrup</a>";
                document.querySelector('.telegram-body').insertBefore(messageDiv, document.querySelector('.task-container'));
            }, 1500);
            
            setTimeout(() => {
                const messageDiv = document.createElement('div');
                messageDiv.className = 'message bot-message';
                messageDiv.textContent = "Remember: This is just a test bot. No actual verification will be done.";
                document.querySelector('.telegram-body').insertBefore(messageDiv, document.querySelector('.task-container').nextSibling);
            }, 3000);
            
            // Handle checkbox changes
            checkboxes.forEach(checkbox => {
                checkbox.addEventListener('change', function() {
                    const label = this.nextElementSibling;
                    if (this.checked) {
                        label.classList.add('completed');
                    } else {
                        label.classList.remove('completed');
                    }
                });
            });
            
            // Handle form submission
            submitBtn.addEventListener('click', function() {
                const allChecked = Array.from(checkboxes).every(checkbox => checkbox.checked);
                
                if (!allChecked) {
                    alert('Please complete all tasks before submitting!');
                    return;
                }
                
                if (!walletInput.value.trim()) {
                    alert('Please enter your SOL wallet address!');
                    return;
                }
                
                // Show loading state
                submitBtn.innerHTML = '<span class="loading"></span> Processing...';
                submitBtn.disabled = true;
                
                // Simulate processing delay
                setTimeout(() => {
                    // Show success message
                    successMessage.style.display = 'block';
                    
                    // Add user message with wallet address
                    const userMessage = document.createElement('div');
                    userMessage.className = 'message user-message';
                    userMessage.textContent = walletInput.value;
                    document.querySelector('.telegram-body').insertBefore(userMessage, walletInput);
                    
                    // Add bot confirmation message
                    const botConfirm = document.createElement('div');
                    botConfirm.className = 'message bot-message';
                    botConfirm.textContent = "Thank you for submitting your wallet address!";
                    document.querySelector('.telegram-body').insertBefore(botConfirm, walletInput);
                    
                    // Clear input and disable button
                    walletInput.disabled = true;
                    submitBtn.textContent = 'Submitted ✓';
                    
                    // Scroll to success message
                    successMessage.scrollIntoView({ behavior: 'smooth' });
                }, 2000);
            });
        });
    </script>
</body>
</html>
