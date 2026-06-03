export interface QuizQuestion {
  id: number
  question: string
  options: string[]
  correctAnswerIndex: number
  category: string
  explanation: string
  rationales: string[]
}
