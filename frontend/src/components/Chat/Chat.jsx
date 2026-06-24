import Input from "../Input/Input";
import LoadingMessage from "./LoadingMessage";
import MessageList from "./MessageList";

const Chat = (props) => {
    const {
        hasMessages,
        sendMessage,
        messages,
        chatRef,
        loading
     } = props

    return(
        <div className="main-content">
            {
                hasMessages
                ?   <div id="chat" className="chat" ref={chatRef}>
                        <MessageList messages={messages}/>
                        { loading && (
                            <LoadingMessage />
                        )}
                    </div>
                : null
            }

                <Input hasMessages={hasMessages}
                        sendMessage={sendMessage}/>
        </div>
    );
}
 
export default Chat;