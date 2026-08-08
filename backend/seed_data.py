"""
Seed Data — Computer Science Rubrics and Sample Questions
Seeded on first startup for demonstration purposes.
"""
from datetime import datetime
import uuid


CS_RUBRIC_CRITERIA = [
    {
        "name": "Conceptual Accuracy",
        "description": "The answer correctly defines and explains the core concept being asked about.",
        "max_score": 4.0,
        "keywords": ["definition", "concept", "principle", "theory", "fundamentals"],
        "weight": 1.0
    },
    {
        "name": "Technical Depth",
        "description": "The answer demonstrates understanding of technical implementation details, algorithms, or mechanics.",
        "max_score": 3.0,
        "keywords": ["algorithm", "implementation", "complexity", "efficiency", "mechanism"],
        "weight": 1.0
    },
    {
        "name": "Use of Examples",
        "description": "The answer includes relevant, correct examples that illustrate the concept.",
        "max_score": 2.0,
        "keywords": ["example", "instance", "for instance", "such as", "illustrate"],
        "weight": 1.0
    },
    {
        "name": "Clarity & Structure",
        "description": "The answer is well-organized, logically structured, and easy to follow.",
        "max_score": 1.0,
        "keywords": ["therefore", "because", "first", "second", "finally", "conclusion"],
        "weight": 1.0
    }
]

DS_RUBRIC_CRITERIA = [
    {
        "name": "Data Structure Understanding",
        "description": "Correctly describes the data structure and its properties.",
        "max_score": 4.0,
        "keywords": ["node", "pointer", "index", "key", "value", "tree", "graph", "stack", "queue", "heap"],
        "weight": 1.0
    },
    {
        "name": "Time Complexity Analysis",
        "description": "Correctly identifies and explains the time complexity of operations.",
        "max_score": 3.0,
        "keywords": ["O(n)", "O(log n)", "O(1)", "O(n^2)", "time complexity", "Big O", "worst case", "average case"],
        "weight": 1.0
    },
    {
        "name": "Practical Application",
        "description": "Demonstrates understanding of when and why to use this data structure.",
        "max_score": 2.0,
        "keywords": ["use case", "application", "advantage", "disadvantage", "when to use", "suitable"],
        "weight": 1.0
    },
    {
        "name": "Accuracy",
        "description": "All statements made are factually correct.",
        "max_score": 1.0,
        "keywords": [],
        "weight": 1.0
    }
]

OS_RUBRIC_CRITERIA = [
    {
        "name": "Core Concept Explanation",
        "description": "Correctly explains the OS concept including its role and purpose.",
        "max_score": 4.0,
        "keywords": ["process", "thread", "memory", "scheduler", "kernel", "system call", "interrupt", "deadlock"],
        "weight": 1.0
    },
    {
        "name": "Mechanism & Working",
        "description": "Explains how the concept works internally, including its mechanism.",
        "max_score": 3.0,
        "keywords": ["mechanism", "how", "steps", "phases", "states", "transition", "queue", "table"],
        "weight": 1.0
    },
    {
        "name": "Real-World Example",
        "description": "Provides a concrete, relevant real-world example.",
        "max_score": 2.0,
        "keywords": ["example", "real world", "for example", "such as", "like", "scenario"],
        "weight": 1.0
    },
    {
        "name": "Precision & Correctness",
        "description": "All technical details are accurate and correctly stated.",
        "max_score": 1.0,
        "keywords": [],
        "weight": 1.0
    }
]


SEED_RUBRICS = [
    {
        "id": "rubric-cs-general",
        "name": "CS General Concepts Rubric",
        "subject": "Computer Science",
        "description": "Standard rubric for evaluating general computer science concept questions.",
        "criteria": CS_RUBRIC_CRITERIA,
        "total_max_score": 10.0
    },
    {
        "id": "rubric-cs-ds",
        "name": "Data Structures & Algorithms Rubric",
        "subject": "Computer Science",
        "description": "Rubric for evaluating data structures and algorithmic complexity questions.",
        "criteria": DS_RUBRIC_CRITERIA,
        "total_max_score": 10.0
    },
    {
        "id": "rubric-cs-os",
        "name": "Operating Systems Rubric",
        "subject": "Computer Science",
        "description": "Rubric for evaluating operating systems concept questions.",
        "criteria": OS_RUBRIC_CRITERIA,
        "total_max_score": 10.0
    }
]

SEED_QUESTIONS = [
    {
        "id": "q-oop-1",
        "rubric_id": "rubric-cs-general",
        "subject": "Computer Science",
        "difficulty": "medium",
        "question_text": "Explain the concept of polymorphism in object-oriented programming with an example.",
        "reference_answer": (
            "Polymorphism is a fundamental concept in object-oriented programming that allows objects of "
            "different classes to be treated as objects of a common superclass. It enables a single interface "
            "to represent different underlying forms (data types). There are two main types: compile-time "
            "polymorphism (method overloading) and runtime polymorphism (method overriding). For example, "
            "a Shape class might have a draw() method. Both Circle and Rectangle extend Shape and override "
            "draw() with their own implementations. When iterating over a list of Shape objects, calling "
            "draw() on each will invoke the correct implementation based on the actual object type at runtime. "
            "This principle promotes code reusability and flexibility."
        )
    },
    {
        "id": "q-oop-2",
        "rubric_id": "rubric-cs-general",
        "subject": "Computer Science",
        "difficulty": "medium",
        "question_text": "What is encapsulation in OOP and why is it important?",
        "reference_answer": (
            "Encapsulation is the OOP principle of bundling data (attributes) and methods that operate on "
            "that data within a single unit (class), while restricting direct access to the internal state "
            "from outside the class. It is implemented using access modifiers: private, protected, and public. "
            "Private attributes are accessed through public getter and setter methods. Encapsulation is "
            "important because it provides data hiding, which protects object integrity by preventing external "
            "code from setting an object's data to an invalid state. It also promotes modularity, makes "
            "code easier to maintain, and allows internal implementation to change without affecting "
            "external code that uses the class."
        )
    },
    {
        "id": "q-ds-1",
        "rubric_id": "rubric-cs-ds",
        "subject": "Computer Science",
        "difficulty": "medium",
        "question_text": "Explain binary search trees (BST) and their time complexity for insertion, deletion, and search.",
        "reference_answer": (
            "A Binary Search Tree (BST) is a hierarchical data structure where each node has at most two "
            "children: a left child and a right child. The key property of a BST is that for any node, all "
            "keys in its left subtree are smaller than the node's key, and all keys in its right subtree are "
            "larger. This ordering property makes BST efficient for search operations. "
            "Time complexity: In a balanced BST, search, insertion, and deletion all have O(log n) average "
            "case time complexity, where n is the number of nodes. However, in the worst case (when the tree "
            "degenerates into a linked list, such as inserting sorted elements), all operations become O(n). "
            "BSTs are used in database indexing, symbol tables in compilers, and implementing sorted sets. "
            "Self-balancing BSTs like AVL trees and Red-Black trees maintain O(log n) worst case."
        )
    },
    {
        "id": "q-ds-2",
        "rubric_id": "rubric-cs-ds",
        "subject": "Computer Science",
        "difficulty": "easy",
        "question_text": "What is a stack data structure? Describe its operations and a real-world use case.",
        "reference_answer": (
            "A stack is a linear data structure that follows the Last In, First Out (LIFO) principle. "
            "Elements are added and removed from the same end, called the 'top' of the stack. "
            "Primary operations include: Push (O(1)) — adds an element to the top; Pop (O(1)) — removes "
            "and returns the top element; Peek/Top (O(1)) — views the top element without removing it; "
            "isEmpty (O(1)) — checks if the stack is empty. "
            "A real-world use case is the function call stack in programming languages. When a function "
            "is called, its execution context is pushed onto the call stack. When it returns, the context "
            "is popped. This enables recursion and proper management of local variables. Other use cases "
            "include undo/redo functionality in text editors and browser history navigation."
        )
    },
    {
        "id": "q-os-1",
        "rubric_id": "rubric-cs-os",
        "subject": "Computer Science",
        "difficulty": "hard",
        "question_text": "Explain deadlock in operating systems. What are the necessary conditions for deadlock to occur?",
        "reference_answer": (
            "A deadlock is a situation in an operating system where a set of processes are blocked "
            "indefinitely because each process is waiting for a resource held by another process in the set. "
            "No process can proceed, creating a permanent standstill. "
            "The four necessary conditions for deadlock (Coffman conditions) are: "
            "1. Mutual Exclusion: At least one resource must be held in a non-sharable mode — only one "
            "process can use the resource at a time. "
            "2. Hold and Wait: A process must be holding at least one resource while waiting to acquire "
            "additional resources held by other processes. "
            "3. No Preemption: Resources cannot be forcibly taken from a process; they must be released "
            "voluntarily. "
            "4. Circular Wait: A circular chain of processes exists where each process holds a resource "
            "needed by the next process in the chain. "
            "All four conditions must hold simultaneously for deadlock to occur. Prevention strategies "
            "include eliminating any one of these conditions through resource ordering or preemption."
        )
    },
    {
        "id": "q-os-2",
        "rubric_id": "rubric-cs-os",
        "subject": "Computer Science",
        "difficulty": "medium",
        "question_text": "What is virtual memory and how does it benefit modern operating systems?",
        "reference_answer": (
            "Virtual memory is a memory management technique that provides each process with the illusion "
            "of having its own large, contiguous address space, even if the actual physical RAM is limited. "
            "It works by mapping virtual addresses (used by processes) to physical addresses (actual RAM "
            "locations) through a mechanism called paging. The memory is divided into fixed-size units "
            "called pages (virtual) and frames (physical). "
            "Benefits of virtual memory: "
            "1. Isolation: Each process has its own virtual address space, preventing accidental access "
            "to other processes' memory, improving security and stability. "
            "2. Memory Overcommitment: Programs can use more memory than physically available by swapping "
            "inactive pages to disk (swap space). "
            "3. Simplified Memory Management: Programmers don't need to worry about physical memory layout. "
            "4. Efficient Memory Sharing: Multiple processes can share the same physical frames (e.g., "
            "shared libraries mapped into multiple virtual address spaces). "
            "The page table translates virtual to physical addresses, with hardware support from the "
            "Memory Management Unit (MMU) for efficient translation."
        )
    }
]


def seed_database(db):
    """Seed the database with CS sample data."""
    from models import Rubric, Question

    # Check if already seeded
    existing = db.query(Rubric).first()
    if existing:
        return

    # Create rubrics
    for rubric_data in SEED_RUBRICS:
        rubric = Rubric(**rubric_data)
        db.add(rubric)

    db.flush()

    # Create questions
    for q_data in SEED_QUESTIONS:
        question = Question(**q_data)
        db.add(question)

    db.commit()
    print("✅ Sample CS data seeded successfully.")
