import { useEffect, useState } from "react"
import ReactMarkdown from "react-markdown";

const TypingMessage = (props) => {
    const {
        text
    } = props
    const [displayed, setDisplayed] = useState("");

    useEffect(() => {
        let i = 0;

        const interval = setInterval(()=> {
            i++;

            setDisplayed(text.slice(0,i))

            if (i >= text.length){
                clearInterval(interval)
            }
        }, 8)

    },[text]);
    return (
        <ReactMarkdown>
            {displayed}
        </ReactMarkdown>

    );
}


export default TypingMessage