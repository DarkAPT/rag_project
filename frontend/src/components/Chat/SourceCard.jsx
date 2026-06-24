const SourceCard = (props) => {
    const {
        source,
        score,
        text
    } = props
    
    return (
        <div className="source-card">
            <div className="source-header">
                <span>{source} </span>

                <span>Score: {score}</span>
            </div>

            <pre>
                {text}
            </pre>
        </div>
    );
}

export default SourceCard