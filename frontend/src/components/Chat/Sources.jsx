import SourceCard from "./SourceCard";

const Sources = (props) => {
    const {
        hits
    } = props

    return (
        <>
        {
            hits.map((hit,index) => (
                <SourceCard
                key={index}
                source={hit.source}
                score={hit.score}
                text={hit.text}
                />
            ))
        }
        </>
    );
}

export default Sources