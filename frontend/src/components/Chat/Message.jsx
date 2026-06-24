import TypingMessage from "./TypewriterText";
import Sources from "./Sources";

const Message = (props) => {
    const {
        role,
        content,
        hits
    } = props

    const hitsLength = hits?.length || 0;

    return (
        <div className={`message ${role}`}>
            {
                role === "user"
                ? (
                    <div className="user-bubble">
                        {content}
                    </div>
                )
                : (
                    <div className="assistant-text">
                        <TypingMessage text={content}/>
                        {hitsLength > 0 && (
                            <details className="sources">
                                <summary>Источники: {hitsLength}</summary>
                                <Sources hits={hits} />
                            </details>
                        )}
                    </div>
                )
            }
        </div>
    );
}

export default Message;