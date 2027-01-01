import { useState } from "react";

interface Props {
    question: string;
    answers: string[];
    answerIndex: number;
}
export const Flashcard = (props: Props) => {
    const { question, answers } = props;
    const [flipped, setFlipped] = useState(false);
    const answerList = answers.map(answer => 
        <li>
            {answer}
        </li>
    )

    const flip = () => {
        setFlipped(!flipped);
    }
    return (
        <div>
            <h1>Flashcard</h1>
            {flipped ? (
                <div>
                    <ul>{answerList}</ul>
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