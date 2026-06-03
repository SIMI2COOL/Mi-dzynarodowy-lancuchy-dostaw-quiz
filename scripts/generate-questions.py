# Generates web/src/quiz/questions.ts from embedded question data
import json
from pathlib import Path

from questions_01_podstawy import QUESTIONS as Q1
from questions_02_logistyka import QUESTIONS as Q2
from questions_03_lancuch import QUESTIONS as Q3
from questions_04_integracja import QUESTIONS as Q4
from questions_05_tsl import QUESTIONS as Q5
from questions_06_dystrybucja import QUESTIONS as Q6
from questions_07_obsluga import QUESTIONS as Q7


def merge_questions() -> list:
    merged = Q1 + Q2 + Q3 + Q4 + Q5 + Q6 + Q7
    for i, q in enumerate(merged):
        q = dict(q)
        q["id"] = i + 1
        merged[i] = q
    return merged


def main():
    all_questions = merge_questions()
    out = Path(__file__).resolve().parents[1] / "web" / "src" / "quiz" / "questions.ts"
    content = (
        "import type { QuizQuestion } from './types'\n\n"
        "export const questions: QuizQuestion[] = "
        + json.dumps(all_questions, ensure_ascii=False, indent=2)
        + "\n\n"
        "export function validateQuestions(qs: readonly QuizQuestion[]): string[] {\n"
        "  const issues: string[] = []\n"
        "  const ids = new Set<number>()\n\n"
        "  for (const q of qs) {\n"
        "    if (ids.has(q.id)) issues.push(`Duplikat id: ${q.id}`)\n"
        "    ids.add(q.id)\n\n"
        "    if (!q.category?.trim()) issues.push(`Puste category (id=${q.id})`)\n"
        "    if (!q.question?.trim()) issues.push(`Puste question (id=${q.id})`)\n"
        "    if (!Array.isArray(q.options) || q.options.length < 2)\n"
        "      issues.push(`Za mało opcji (id=${q.id})`)\n"
        "    if (q.correctAnswerIndex < 0 || q.correctAnswerIndex >= q.options.length)\n"
        "      issues.push(`Błędny correctAnswerIndex (id=${q.id})`)\n"
        "    if (!Array.isArray(q.rationales) || q.rationales.length !== q.options.length)\n"
        "      issues.push(`rationales != options (id=${q.id})`)\n"
        "  }\n\n"
        "  return issues\n"
        "}\n"
    )
    out.write_text(content, encoding="utf-8")
    print(f"Wrote {len(all_questions)} questions to {out}")


if __name__ == "__main__":
    main()
