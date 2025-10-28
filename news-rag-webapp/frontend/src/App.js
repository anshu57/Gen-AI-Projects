import React, { useState } from 'react';
import Chat from './components/Chat';
import InputBar from './components/InputBar';

const App = () => {
    const [messages, setMessages] = useState([]);

    const handleSendMessage = async (message) => {
        setMessages([...messages, { text: message, sender: 'user' }]);
        
        // Call the backend API to get the response
        const response = await fetch('/api/get-response', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ query: message }),
        });
        
        const data = await response.json();
        setMessages([...messages, { text: message, sender: 'user' }, { text: data.answer, sender: 'bot' }]);
    };

    return (
        <div className="App">
            <h1>News RAG Web App</h1>
            <Chat messages={messages} />
            <InputBar onSendMessage={handleSendMessage} />
        </div>
    );
};

export default App;