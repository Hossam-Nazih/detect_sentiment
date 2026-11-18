import React, { useState } from 'react'
import axios from 'axios'

const FacebookSentimentAnalyzer = () => {
    const [UserInput, setUserInput] = useState('');
    const [Sentiment, setSentiment] = useState('');
    const [Reply, setReply] = useState('');

    const handleInputChange = (e) => {
        setUserInput(e.target.value);
    };
    const analyzeSentiment = async () => {
        try {
            const response = await axios.post('http://127.0.0.1:5000/predictFacebook', {
                text: UserInput,
            });
            setSentiment(response.data.sentiment);
            setReply(''); // Reset reply
        }
        catch (error) {
            console.error("Error: ", error);
        }
    };

    const generateReply = async () => {
        try {
            const response = await axios.post('http://127.0.0.1:5000/generateReply', {
                text: UserInput,
                sentiment: Sentiment
            });
            setReply(response.data.reply);
        } catch (error) {
            console.error("Error generating reply:", error);
        }
    };

    return (
        <div className="analyzer-container facebook-theme">
            <div className="analyzer-header">
                <h2>Facebook Sentiment Analysis</h2>
            </div>
            <div className="section-divider"></div>
            <div className="input-group">
                <textarea
                    rows="4"
                    cols="50"
                    value={UserInput}
                    onChange={handleInputChange}
                    placeholder="Enter a post to analyze..."
                ></textarea>
            </div>
            <button className="analyze-btn" onClick={analyzeSentiment}>Analyze Sentiment</button>

            {Sentiment && (
                <div className="result-card">
                    <p>
                        Predicted Sentiment:
                        <span className={`sentiment-badge sentiment-${Sentiment.toLowerCase()}`}>
                            {Sentiment}
                        </span>
                    </p>

                    <button className="reply-btn" onClick={generateReply}>
                        ✨ Generate AI Reply
                    </button>

                    {Reply && (
                        <div className="reply-box">
                            <h4>Suggested Reply:</h4>
                            <button className="copy-btn" onClick={() => navigator.clipboard.writeText(Reply)}>Copy</button>
                            <p className="reply-text">"{Reply}"</p>
                        </div>
                    )}
                </div>
            )}
        </div>
    )
};

export default FacebookSentimentAnalyzer
