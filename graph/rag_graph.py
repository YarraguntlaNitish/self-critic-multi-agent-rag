from agents.retriever import retrieve_docs
from agents.generator import generate_answer
from agents.refiner import refine_answer
from agents.regenerator import regenerate_answer

from agents.critics.factual import factual_critic
from agents.critics.reasoning import reasoning_critic
from agents.critics.clarity import clarity_critic


def aggregate(factual, reasoning, clarity):
    return int(factual["score"] * 0.5 + reasoning["score"] * 0.3 + clarity["score"] * 0.2)


def run_pipeline(query, vectorstore, memory):

    history = []
    context = retrieve_docs(vectorstore, query)
    answer = generate_answer(query, context, memory.get())

    for i in range(3):

        factual = factual_critic(query, answer, context)
        reasoning = reasoning_critic(answer)
        clarity = clarity_critic(answer)

        score = aggregate(factual, reasoning, clarity)

        history.append({
            "iteration": i,
            "answer": answer,
            "score": score,
            "factual": factual,
            "reasoning": reasoning,
            "clarity": clarity
        })

        if score >= 8:
            break
        elif score >= 5:
            answer = refine_answer(query, answer, factual, context)
        else:
            answer = regenerate_answer(query, context)

    memory.add(query, answer)

    return {
        "final_answer": answer,
        "history": history
    }