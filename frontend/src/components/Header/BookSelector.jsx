const BookSelector = (props) => {
    const {
        books,
        selectedBook,
        setSelectedBook
    } = props
    if (books.length === 0) {
        return (
          <select id="book" className="book-select">
            <option value="">Нет доступных книг</option>
          </select>
        );
      }

    return ( 
    <select id="book" className="book-select"
            value={selectedBook}
            onChange={(e) => setSelectedBook(e.target.value)}>
        {books.map((book,index) => (
            <option key={index} value={book}>
                {book}
            </option>
        ))}
    </select>
     );
}

export default BookSelector;