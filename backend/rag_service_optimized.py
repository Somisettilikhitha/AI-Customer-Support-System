
import re
from collections import Counter
from pathlib import Path
from math import log, sqrt

import numpy as np


# ============================================================
# CONFIGURATION
# ============================================================

TOP_K = 3
SIMILARITY_THRESHOLD = 0.50

FALLBACK_ANSWER = (
    "I don't have enough information to answer that question."
)

DOCUMENTS_PATH = (
    Path(__file__).resolve().parent
    / "data"
    / "faq_documents.npy"
)


# ============================================================
# STOP WORDS
# ============================================================

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be",
    "can", "could", "do", "does", "for", "from",
    "how", "i", "in", "is", "it", "me", "my",
    "of", "on", "or", "our", "please", "the",
    "to", "what", "when", "where", "which",
    "who", "why", "with", "you", "your",
    "this", "that", "we", "would", "should",
    "will", "again", "tried"
}


# ============================================================
# WORD NORMALIZATION
# ============================================================


WORD_SYNONYMS = {
    # Payment failure synonyms
    "failing": "fail",
    "failed": "fail",
    "failure": "fail",
    "declined": "fail",
    "decline": "fail",

    # Crash-related synonyms
    "crashes": "crash",
    "crashing": "crash",
    "crashed": "crash",

    # Purchase-related synonyms
    "purchases": "purchase",
    "purchased": "purchase",

    # Order and shipment synonyms
    "orders": "order",
    "shipment": "order",
    "shipments": "order",

    # Payment synonyms
    "payments": "payment",

    # Return and refund synonyms
    "returns": "return",
    "refunded": "refund",
    "refunding": "refund",

    # Account creation synonyms
    "register": "create",
    "registration": "create",
    "registered": "create"
}



def normalize_word(word: str) -> str:

    return WORD_SYNONYMS.get(word, word)


# ============================================================
# RETURN CONDITION TERMS
# ============================================================

RETURN_CONDITION_TERMS = {
    "gift",
    "discount",
    "coupon",
    "credit",
    "receipt",
    "packaging",
    "damaged",
    "damage",
    "broken",
    "clearance",
    "sale",
    "bundle",
    "shipping",
    "wrong",
    "changed",
    "mind",
    "opened",
    "used",
    "defective",
    "promotional",
    "card"
}


# ============================================================
# LOAD FAQ DOCUMENTS
# ============================================================

print("Loading stored FAQ documents...")

if not DOCUMENTS_PATH.exists():

    raise FileNotFoundError(
        f"FAQ documents file not found: {DOCUMENTS_PATH}. "
        "Ensure backend/data/faq_documents.npy exists."
    )

documents = np.load(
    DOCUMENTS_PATH,
    allow_pickle=True
)

documents = [
    str(document)
    for document in documents
]

print(f"Loaded {len(documents)} FAQ documents.")
print("Lightweight FAQ retrieval service initialized.")


# ============================================================
# TEXT TOKENIZATION
# ============================================================

def tokenize(text: str) -> list[str]:

    if not text:
        return []

    words = re.findall(
        r"[a-z0-9]+",
        str(text).lower()
    )

    tokens = []

    for word in words:

        if word in STOP_WORDS or len(word) <= 1:
            continue

        tokens.append(
            normalize_word(word)
        )

    return tokens


# ============================================================
# EXTRACT FAQ QUESTION
# ============================================================

def extract_faq_question(document: str) -> str:

    if not document:
        return ""

    match = re.search(
        r"Question:\s*(.*?)(?=\n\s*Answer:)",
        str(document),
        re.IGNORECASE | re.DOTALL
    )

    if match:

        return match.group(1).strip()

    return str(document).strip()


# =================================
# PRECOMPUTE FAQ TF-IDF DATA
# =================================

print("Precomputing FAQ TF-IDF data...")

# Tokenize all FAQ questions once
FAQ_QUESTION_TOKENS = [
    tokenize(extract_faq_question(document))
    for document in documents
]

# Count how many FAQ questions contain each word
FAQ_DOCUMENT_FREQUENCY = Counter()

for tokens in FAQ_QUESTION_TOKENS:
    FAQ_DOCUMENT_FREQUENCY.update(set(tokens))

TOTAL_FAQ_QUESTIONS = len(FAQ_QUESTION_TOKENS)


def create_tfidf_vector(tokens):
    """Create a TF-IDF vector using precomputed document frequencies."""

    term_counts = Counter(tokens)
    vector = {}

    for word, count in term_counts.items():

        df = FAQ_DOCUMENT_FREQUENCY.get(word, 0)

        idf = log(
            (TOTAL_FAQ_QUESTIONS + 1) / (df + 1)
        ) + 1

        vector[word] = count * idf

    return vector


# Precompute and store every FAQ question's TF-IDF vector
FAQ_TFIDF_VECTORS = {
    extract_faq_question(document): create_tfidf_vector(tokens)
    for document, tokens in zip(documents, FAQ_QUESTION_TOKENS)
}

print("FAQ TF-IDF data precomputed successfully.")


# ============================================================
# EXTRACT FAQ ANSWER
# ============================================================

def extract_faq_answer(document: str) -> str:

    if not document:
        return ""

    document = str(document).strip()

    match = re.search(
        r"Answer:\s*(.*)",
        document,
        re.IGNORECASE | re.DOTALL
    )

    if match:

        return match.group(1).strip()

    return document


# ============================================================
# COSINE SIMILARITY
# ============================================================

def cosine_similarity(
    query_tokens,
    document_tokens
):

    query_counts = Counter(query_tokens)

    document_counts = Counter(document_tokens)

    if not query_counts or not document_counts:

        return 0.0

    common_terms = (
        set(query_counts)
        .intersection(document_counts)
    )

    dot_product = sum(
        query_counts[word] * document_counts[word]
        for word in common_terms
    )

    query_norm = sum(
        value ** 2
        for value in query_counts.values()
    ) ** 0.5

    document_norm = sum(
        value ** 2
        for value in document_counts.values()
    ) ** 0.5

    if query_norm == 0 or document_norm == 0:

        return 0.0

    return dot_product / (
        query_norm * document_norm
    )
# =============================
# TFDF SIMILARITY
# =============================


def tfidf_similarity(
    query: str,
    faq_question: str
) -> float:
    """
    Calculate TF-IDF cosine similarity using
    precomputed FAQ document frequencies and vectors.
    """

    query_tokens = tokenize(query)

    if not query_tokens or not faq_question:
        return 0.0

    query_vector = create_tfidf_vector(query_tokens)

    faq_vector = FAQ_TFIDF_VECTORS.get(
        faq_question,
        {}
    )

    if not query_vector or not faq_vector:
        return 0.0

    common_words = (
        set(query_vector) & set(faq_vector)
    )

    dot_product = sum(
        query_vector[word] * faq_vector[word]
        for word in common_words
    )

    query_norm = sqrt(
        sum(value ** 2 for value in query_vector.values())
    )

    faq_norm = sqrt(
        sum(value ** 2 for value in faq_vector.values())
    )

    if query_norm == 0 or faq_norm == 0:
        return 0.0

    return round(
        dot_product / (query_norm * faq_norm),
        4
    )


# =============================
# KEYWORD SIMILARITY
# =============================


def keyword_phrase_similarity(
    query: str,
    faq_question: str
) -> float:
    """
    Calculate similarity using keyword overlap
    and matching two-word or three-word phrases.
    """

    query_tokens = tokenize(query)
    faq_tokens = tokenize(faq_question)

    if not query_tokens or not faq_tokens:
        return 0.0

    # 1. Calculate keyword coverage
    query_words = set(query_tokens)
    faq_words = set(faq_tokens)

    keyword_score = (
        len(query_words & faq_words)
        / len(query_words)
    )

    # 2. Extract two-word and three-word phrases
    def extract_phrases(tokens):
        phrases = set()

        for size in (2, 3):
            for i in range(len(tokens) - size + 1):
                phrase = tuple(tokens[i:i + size])
                phrases.add(phrase)

        return phrases

    query_phrases = extract_phrases(query_tokens)
    faq_phrases = extract_phrases(faq_tokens)

    # 3. Calculate phrase coverage
    if query_phrases:
        phrase_score = (
            len(query_phrases & faq_phrases)
            / len(query_phrases)
        )
    else:
        phrase_score = 0.0

    # 4. Combine keyword and phrase scores
    final_score = (
        0.65 * keyword_score
        + 0.35 * phrase_score
    )

    return round(final_score, 4)

# ============================================================
# CHECK GENERAL RETURN QUESTION
# ============================================================

def is_general_return_query(query: str) -> bool:

    query_tokens = set(tokenize(query))

    return (
        "return" in query_tokens
        and not query_tokens.intersection(
            RETURN_CONDITION_TERMS
        )
    )


# ============================================================
# CHECK CONDITION-SPECIFIC RETURN FAQ
# ============================================================

def is_specific_return_faq(
    faq_question: str
) -> bool:

    faq_tokens = set(tokenize(faq_question))

    return (
        "return" in faq_tokens
        and bool(
            faq_tokens.intersection(
                RETURN_CONDITION_TERMS
            )
        )
    )


# ============================================================
# CALCULATE SIMILARITY
# ============================================================

def calculate_similarity(
    query: str,
    faq_question: str
) -> float:

    query_tokens = tokenize(query)

    faq_tokens = tokenize(faq_question)

    if not query_tokens or not faq_tokens:

        return 0.0

    # 1. Cosine similarity
    cosine_score = cosine_similarity(
        query_tokens,
        faq_tokens
    )

    # 2. Existing query coverage
    query_coverage = (
        len(
            set(query_tokens)
            & set(faq_tokens)
        )
        / len(set(query_tokens))
    )

    # 3. New TF-IDF similarity
    tfidf_score = tfidf_similarity(
        query,
        faq_question
    )

    # 4. Keyword and phrase similarity
    keyword_score = keyword_phrase_similarity(
        query,
        faq_question
    )

    # 5. Combine all four scores
    score = (
        0.45 * cosine_score
        + 0.20 * query_coverage
        + 0.25 * tfidf_score
        + 0.10 * keyword_score
    )

    return round(
        min(1.0, score),
        4
    )
# =====================


def has_topic_conflict(
    query: str,
    faq_question: str
) -> bool:
    """
    Detect important topic mismatches between
    a customer query and an FAQ question.
    """

    query_tokens = set(tokenize(query))
    faq_tokens = set(tokenize(faq_question))

    topic_groups = {
        "refund": {"refund", "money"},
        "shipping": {"shipping", "delivery", "ship"},
        "payment": {"payment", "card"},
        "return": {"return"},
        "order": {"order"},
        "account": {"account", "login", "password"},
    }

    query_topics = {
        topic
        for topic, keywords in topic_groups.items()
        if query_tokens & keywords
    }

    faq_topics = {
        topic
        for topic, keywords in topic_groups.items()
        if faq_tokens & keywords
    }

    if not query_topics or not faq_topics:
        return False

    return query_topics.isdisjoint(faq_topics)



# ============================================================
# RETRIEVE RELEVANT FAQ DOCUMENTS
# ============================================================

def retrieve_documents(
    query: str,
    top_k: int = TOP_K
):

    if not query or not query.strip():

        return []

    scored_documents = []

    general_return_query = is_general_return_query(
        query
    )

    for document in documents:

        faq_question = extract_faq_question(
            document
        )

        # For a general return question, skip
        # FAQs that introduce a special condition.
        if (
            general_return_query
            and is_specific_return_faq(faq_question)
        ):

            continue

        # Preserve the general return-policy FAQ.
        # Do not reject it because of topic differences.
        is_general_return_faq = (
            general_return_query
            and "return policy" in faq_question.lower()
        )

        # Skip FAQs with conflicting topics.
        if (
            not is_general_return_faq
            and has_topic_conflict(
                query,
                faq_question
            )
        ):

            continue

        score = calculate_similarity(
            query,
            faq_question
        )

        # Give the general return-policy FAQ
        # a useful baseline match for general queries.
        if is_general_return_faq:

            score = max(score, 0.60)

        if score > 0:

            scored_documents.append({

                "document": document,

                "score": float(score)

            })

    scored_documents.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return scored_documents[:max(1, top_k)]


# ============================================================
# VALIDATE ANSWER
# ============================================================

def validate_generated_answer(
    answer: str | None,
    query: str
) -> str:

    if answer is None or query is None:

        return ""

    answer = answer.strip()

    query = query.strip()

    if not answer or not query:

        return ""

    normalized_answer = " ".join(
        answer.lower().split()
    )

    normalized_query = " ".join(
        query.lower().split()
    )

    if (
        normalized_answer.rstrip("?")
        == normalized_query.rstrip("?")
    ):

        print(
            "Retrieved answer repeats the customer question."
        )

        return ""

    if len(normalized_answer) < 20:

        print(
            "Retrieved answer is too short or incomplete."
        )

        return ""

    return answer


# ============================================================
# LIGHTWEIGHT ANSWER GENERATION
# ============================================================

def generate_ai_answer(
    query: str,
    faq_context: str
) -> str:

    answer = extract_faq_answer(
        faq_context
    )

    return validate_generated_answer(
        answer,
        query
    )


# ============================================================
# MAIN RAG FUNCTION
# ============================================================

def generate_answer(
    query: str,
    top_k: int = TOP_K
):

    if query is None or not query.strip():

        return {

            "question": "" if query is None else query,

            "answer": FALLBACK_ANSWER,

            "sources": [],

            "confidence": 0.0
        }

    query = query.strip()

    # Retrieve relevant FAQ documents.
    results = retrieve_documents(
        query,
        top_k
    )

    if not results:

        print(
            "No matching FAQ documents retrieved."
        )

        return {

            "question": query,

            "answer": FALLBACK_ANSWER,

            "sources": [],

            "confidence": 0.0
        }

    best_score = results[0]["score"]

    print("\n============================================")
    print("LIGHTWEIGHT FAQ QUERY")
    print("============================================")

    print(f"Question: {query}")

    print(
        f"Best FAQ match score: {best_score:.4f}"
    )

    # Check similarity threshold.
    if best_score < SIMILARITY_THRESHOLD:

        print(
            "Match score below threshold. "
            "Returning fallback response."
        )

        return {

            "question": query,

            "answer": FALLBACK_ANSWER,

            "sources": results,

            "confidence": best_score
        }

    # Get the best matching FAQ.
    best_document = results[0]["document"]

    print("\nRetrieved FAQ:")

    print(best_document)

    # Extract the stored FAQ answer.
    faq_answer = extract_faq_answer(
        best_document
    )

    # Validate the answer.
    validated_answer = validate_generated_answer(
        faq_answer,
        query
    )

    if validated_answer:

        final_answer = validated_answer

        print(
            "\nUsing retrieved FAQ answer "
            "(without a local text-generation model)."
        )

    else:

        final_answer = FALLBACK_ANSWER

        print(
            "\nNo valid FAQ answer found. "
            "Using fallback response."
        )

    print(f"\nFinal answer: {final_answer}")

    return {

        "question": query,

        "answer": final_answer,

        "sources": results,

        "confidence": best_score
    }


# ============================================================
# PRINT ALL RETURN-RELATED FAQ DOCUMENTS
# ============================================================

def print_return_related_faqs():

    print("\n")

    print("=" * 70)

    print("ALL RETURN-RELATED FAQ QUESTIONS")

    print("=" * 70)

    found = False

    for document in documents:

        faq_question = extract_faq_question(
            document
        )

        faq_answer = extract_faq_answer(
            document
        )

        searchable_text = (
            faq_question + " " + faq_answer
        ).lower()

        if (
            "return" in searchable_text
            or "refund" in searchable_text
        ):

            found = True

            print("\nFAQ QUESTION:")

            print(faq_question)

            print("\nFAQ ANSWER:")

            print(faq_answer)

            print("-" * 70)

    if not found:

        print("No return-related FAQs found.")



# ============================================================
# TEST CASES
# ============================================================

if __name__ == "__main__":

    # ========================================================
    # 1. TF-IDF SIMILARITY TEST
    # ========================================================

    print("\n===== TF-IDF SIMILARITY TEST =====")

    test_query = "Why did my payment fail?"

    for document in documents:

        faq_question = extract_faq_question(document)

        score = tfidf_similarity(
            test_query,
            faq_question
        )

        if score > 0:

            print(f"\nFAQ: {faq_question}")
            print(f"TF-IDF Score: {score}")


    # ========================================================
    # 2. KEYWORD AND PHRASE MATCHING TEST
    # ========================================================

    print("\n===== KEYWORD AND PHRASE MATCHING TEST =====")

    test_cases = [
        (
            "How can I track my shipment?",
            "How can I track my order?"
        ),
        (
            "What payment methods can I use?",
            "What payment methods do you accept?"
        ),
        (
            "My payment failed during checkout",
            "Why was my card payment declined?"
        ),
        (
            "How do I create an account?",
            "How can I register a new account?"
        )
    ]

    for query, faq_question in test_cases:

        score = keyword_phrase_similarity(
            query,
            faq_question
        )

        print("\nCustomer Query:", query)
        print("FAQ Question:", faq_question)
        print("Keyword and Phrase Score:", score)


    # ========================================================
    # 3. EXISTING FAQ RETRIEVAL TEST QUESTIONS
    # ========================================================

    test_questions = [

    # Existing 11 test questions
    "Where can I track my shipment?",

    "What payment methods can I use?",

    "Can I return a product I purchased?",

    "How do I create an account?",

    "Can I cancel my order before it is shipped?",

    "What is your company's office address?",

    "My payment is still failing. I tried again "
    "but the payment was declined.",

    "My card payment was declined during checkout.",

    "Why did my payment fail?",

    "Can I return a product if it was purchased as a gift?",

    "Can I return a product if I changed my mind?",


    # New unseen customer queries
    "I haven't received my order yet. What can I do?",

    "Can I get my money back after returning an item?",

    "I forgot my password. How can I reset it?",

    "My account is locked. How do I access it?",

    "Do you deliver internationally?",

    "Can I change my shipping address after placing an order?",

    "The product I received is damaged. What should I do?",

    "How long does a refund usually take?"
]
    
    print("\n")
    print("=" * 70)
    print("LIGHTWEIGHT FAQ RETRIEVAL TEST")
    print("=" * 70)

    for number, query in enumerate(
        test_questions,
        start=1
    ):

        print("\n")
        print("=" * 70)
        print(f"TEST {number}")
        print("=" * 70)

        print(f"Question: {query}")

        result = generate_answer(query)

        print("\nGenerated Answer:")
        print("-------------------------")

        print(result["answer"])

        print(
            f"\nFAQ Match Confidence: "
            f"{result['confidence']:.4f}"
        )

        if result["sources"]:

            source = result["sources"][0]

            print("\nTop Retrieved FAQ:")
            print(source["document"])

        else:

            print("No source retrieved.")


    # ========================================================
    # 4. DISPLAY RETURN-RELATED FAQ ENTRIES
    # ========================================================

    print("\n===== RETURN-RELATED FAQ ENTRIES =====")

    print_return_related_faqs()


    # ========================================================
    # 5. TEST TOPIC CONFLICT VALIDATION
    # ========================================================

    print("\n===== TESTING TOPIC CONFLICT VALIDATION =====")

    topic_test_cases = [

        (
            "How long does a refund usually take?",
            "How long does shipping take?"
        ),

        (
            "My payment failed",
            "Why was my payment declined?"
        ),

        (
            "How can I reset my password?",
            "My account is locked. How can I regain access?"
        )
    ]

    for query, faq_question in topic_test_cases:

        result = has_topic_conflict(
            query,
            faq_question
        )

        print("\nCustomer Query:", query)
        print("FAQ Question:", faq_question)
        print("Topic Conflict:", result)


    # ========================================================
    # 6. TEST COMPLETION
    # ========================================================

    print("\n")
    print("=" * 70)
    print("ALL LIGHTWEIGHT FAQ TESTS COMPLETED")
    print("=" * 70)

