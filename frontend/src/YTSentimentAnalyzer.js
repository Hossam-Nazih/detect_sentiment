import React from 'react'
import { useState } from 'react'
import axios from 'axios'

const YTSentimentAnalyzer = () => {
    const [input, setInput] = useState('')
    const [sentiment, setSentiment] = useState('')
    const [vader, setVader] = useState('')
    const [videoUrl, setVideoUrl] = useState('')
    const [videoStats, setVideoStats] = useState(null)
    const [loading, setLoading] = useState(false)
    const [reply, setReply] = useState('')

    const handleInputChange = (e) => {
        setInput(e.target.value)
    };

    const handleUrlChange = (e) => {
        setVideoUrl(e.target.value)
    }

    const analyze = async () => {
        try {
            const response = await axios.post('http://127.0.0.1:5000/predictYT', {
                comment: input,
            });
            console.log(response.data)
            setSentiment(response.data.sentiment)
            setVader(response.data.vader_score)
            setReply('') // Reset reply
        }
        catch (error) {
            console.error("Error: ", error)
        }

    }

    const generateReply = async () => {
        try {
            const response = await axios.post('http://127.0.0.1:5000/generateReply', {
                text: input,
                sentiment: sentiment
            });
            setReply(response.data.reply);
        } catch (error) {
            console.error("Error generating reply:", error);
        }
    };

    const analyzeVideo = async () => {
        setLoading(true)
        setVideoStats(null)
        try {
            const response = await axios.post('http://127.0.0.1:5000/predictYTVideo', {
                url: videoUrl
            })
            setVideoStats(response.data)
        } catch (error) {
            console.error("Error analyzing video:", error)
        }
        setLoading(false)
    }

    return (
        <div className="analyzer-container youtube-theme">
            <div className="analyzer-header">
                <h2>YouTube Sentiment Analysis</h2>
            </div>

            <div className="section-divider">
                <div className="input-group">
                    <h3>Analyze Single Comment</h3>
                    <textarea
                        rows="4"
                        cols="50"
                        value={input}
                        onChange={handleInputChange}
                        placeholder="Enter a comment to analyze..."
                    ></textarea>
                </div>
                <button className="analyze-btn" onClick={analyze}>Analyze Comment</button>

                {sentiment && (
                    <div className="result-card">
                        <p>
                            Predicted Sentiment:
                            <span className={`sentiment-badge sentiment-${sentiment.toLowerCase()}`}>
                                {sentiment}
                            </span>
                        </p>

                        <button className="reply-btn" onClick={generateReply}>
                            ✨ Generate AI Reply
                        </button>

                        {reply && (
                            <div className="reply-box">
                                <h4>Suggested Reply:</h4>
                                <button className="copy-btn" onClick={() => navigator.clipboard.writeText(reply)}>Copy</button>
                                <p className="reply-text">"{reply}"</p>
                            </div>
                        )}

                        {vader && (
                            <div className="stats-grid" style={{ marginTop: '1.5rem' }}>
                                <div className="stat-item">
                                    <span className="stat-label">Compound</span>
                                    <span className="stat-value">{vader.compound}</span>
                                </div>
                                <div className="stat-item">
                                    <span className="stat-label">Positive</span>
                                    <span className="stat-value">{vader.pos}</span>
                                </div>
                                <div className="stat-item">
                                    <span className="stat-label">Neutral</span>
                                    <span className="stat-value">{vader.neu}</span>
                                </div>
                                <div className="stat-item">
                                    <span className="stat-label">Negative</span>
                                    <span className="stat-value">{vader.neg}</span>
                                </div>
                            </div>
                        )}
                    </div>
                )}
            </div>

            <div>
                <div className="input-group">
                    <h3>Analyze Video Comments</h3>
                    <input
                        type="text"
                        value={videoUrl}
                        onChange={handleUrlChange}
                        placeholder="Enter YouTube Video URL"
                    />
                </div>
                <button className="analyze-btn" onClick={analyzeVideo} disabled={loading}>
                    {loading ? 'Analyzing...' : 'Analyze Video'}
                </button>

                {videoStats && !videoStats.error && (
                    <div className="result-card">
                        <h4>Analysis Results (based on ~50 comments)</h4>
                        <div className="stats-grid">
                            <div className="stat-item">
                                <span className="stat-label">Positive</span>
                                <span className="stat-value" style={{ color: 'var(--success)' }}>{videoStats.positive_percent.toFixed(1)}%</span>
                            </div>
                            <div className="stat-item">
                                <span className="stat-label">Neutral</span>
                                <span className="stat-value" style={{ color: 'var(--warning)' }}>{videoStats.neutral_percent.toFixed(1)}%</span>
                            </div>
                            <div className="stat-item">
                                <span className="stat-label">Negative</span>
                                <span className="stat-value" style={{ color: 'var(--error)' }}>{videoStats.negative_percent.toFixed(1)}%</span>
                            </div>
                            <div className="stat-item">
                                <span className="stat-label">Analyzed</span>
                                <span className="stat-value">{videoStats.total_analyzed}</span>
                            </div>
                        </div>
                    </div>
                )}
                {videoStats && videoStats.error && (
                    <div className="result-card" style={{ borderColor: 'var(--error)' }}>
                        <p style={{ color: 'var(--error)' }}>Error: {videoStats.error}</p>
                    </div>
                )}
            </div>
        </div>
    )
}

export default YTSentimentAnalyzer