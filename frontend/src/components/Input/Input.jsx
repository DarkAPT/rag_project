import { useState } from "react";
import WelcomeScreen from "./WelcomeScreen";

const Input = (props) => {
    const {
        hasMessages,
        sendMessage
    } = props

    const [question, setQuestion] = useState("");
    const handleSubmit = () => { 
        if (!question || question.trim() === '') {
            return;
        }
        sendMessage(question);
         setQuestion(""); 
        };


    return(
        <div id="input-area"
        className={
            `input-area ${!hasMessages ? "centered" : "bottom"}`}>
            
            {!hasMessages && <WelcomeScreen />}

            <div className="input-wrapper">
                <input
                    id="question"
                    type="text"
                    value={question}
                    onChange={(e) => setQuestion(e.target.value)}
                    onKeyDown={(e) => {
                        if (e.key === "Enter"){
                            handleSubmit();
                        }
                    }}
                    placeholder="Задайте вопрос по книге..."
                />
                <button onClick={handleSubmit}>Отправить</button>
            </div>
        </div>
    );
}
 
export default Input;