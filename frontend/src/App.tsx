import { useState } from 'react'
import { Flashcard } from './components'
import './App.css'

function App() {

  return (
    <>
      <Flashcard
        question='How are you?'
        answers={["Good", "Bad"]}
        answerIndex={1}
        />
    </>
  )
}

export default App
