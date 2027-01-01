import { useState } from "react";

interface Props {
    question: string;
    answer: string;
}
export const Flashcard = (props: Props) => {
    const { question, answer } = props;
    const [flipped, setFlipped] = useState(false);

    const flip = () => {
        setFlipped(!flipped);
    }
    return (
        <div>
            <h1>Flashcard</h1>
            {flipped ? (
                <div>
                    <span>{answer}</span>
                </div>
            ) : (
                <div>
                    <span>{question}</span>
                </div>
            )}
            <button onClick={flip}>
                        Flip
            </button>
        </div>
    )
}