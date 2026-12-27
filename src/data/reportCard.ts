/** What each past policy is graded on, in table order. */
export const gradedOn = [
  { criterion: 'The goal', question: 'What problem was the city trying to fix?' },
  { criterion: 'The result', question: 'What changed, in numbers?' },
  { criterion: 'The cost', question: 'What did it cost, and who paid?' },
  { criterion: 'The side effects', question: 'Did it cause new problems?' },
  { criterion: 'The lesson', question: 'Would it work somewhere else?' },
];

/** DRAFT wording. Replace with the real rubric before any grade is given. */
export const gradingKey = [
  { grade: 'A', meaning: 'It worked. Other cities should copy it.' },
  { grade: 'B', meaning: 'It helped a lot, with limits.' },
  { grade: 'C', meaning: 'It helped a little.' },
  { grade: 'D', meaning: 'It cost more than it gave back.' },
  { grade: 'F', meaning: 'It did nothing, or made things worse.' },
];
