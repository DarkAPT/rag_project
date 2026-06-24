import { useState,useEffect, useRef } from "react";
import Chat from "../components/Chat/Chat";
import Header from "../components/Header/Header";

const RagChat = () => {
    const [selectedBook, setSelectedBook] = useState("");
    const [books, setBooks] = useState([]);
    const [messages, setMessages] = useState([]);
    const hasMessages = messages.length > 0
    const chatRef = useRef();
    const [loading,setLoading] = useState([false]);

    const sendMessage = async (question) => {
        const userMessage = {
            role: "user",
            content: question
        };
    
        setMessages(prev => [...prev, userMessage]);

        let assistantMessage;

        if (!selectedBook) return;

        setLoading(true);
        
        try{
            const response = await fetch("http://localhost:8000/api/request", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    question: question,
                    book_name: selectedBook
                })
            });

            if (!response.ok) {
                throw new Error("Server error");
            }
        
            const data = await response.json();
    
            assistantMessage = {
                role: "assistant",
                content: data.message,
                hits: data.hits
            };
        } catch(err){
           assistantMessage = {
                role: "assistant",
                content: "Произошла ошибка при обращении к серверу."
            };
        }
        finally {
            setLoading(false);
        }
    
        setMessages(prev => [
            ...prev,
            assistantMessage
        ]);
    };

    useEffect(() => {
        const loadBooks = async () => {
            const response = await fetch("http://localhost:8000/api/books");
            const data = await response.json();
    
            setBooks(data);
    
            if (data.length > 0) {
                setSelectedBook(data[0]);
            }
        };
    
        loadBooks();
    }, []);

    useEffect(() => {
        chatRef.current?.scrollTo(
            0,
            chatRef.current.scrollHeight
        );
    },[messages]);

    return (
        <div className="container">
            <Header books={books}
                    selectedBook={selectedBook}
                    setSelectedBook={setSelectedBook}/>
            <Chat hasMessages={hasMessages}
                    sendMessage={sendMessage}
                    messages={messages}
                    chatRef={chatRef}
                    loading={loading} />
        </div>
    );
}

export default RagChat