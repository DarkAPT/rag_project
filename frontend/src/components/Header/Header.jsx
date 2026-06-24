import BookSelector from "./BookSelector";

const Header = (props) => {
    const {
        books,
        selectedBook,
        setSelectedBook
    } = props
    return(
        <div className="header">

        <BookSelector books={books}
                        selectedBook={selectedBook}
                        setSelectedBook={setSelectedBook}/>
    
        <div className="info-box">
            Выберите книгу по которой хотите задать вопрос
        </div>
    
    </div>
    );
    }

export default Header;