import Message from "./Message";

const MessageList = ({messages}) => {
    return ( 
        <>
            {
                messages.map((message,index) => (
                    <Message
                    key={index}
                    role={message.role}
                    content={message.content}
                    hits={message.hits}
                    />
                ))
            }
        </>
     );
}

export default MessageList;