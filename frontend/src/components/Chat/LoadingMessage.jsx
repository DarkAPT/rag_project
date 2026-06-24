const LoadingMessage = () => {
    return (
        <div className="message assistant">
            <div className="assistant-loading">
                Думаю
                <span className="loading-dots">
                    <span>.</span>
                    <span>.</span>
                    <span>.</span>
                </span>
            </div>
        </div>
    );
};

export default LoadingMessage;