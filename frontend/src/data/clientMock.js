export const clientStats = [
  { label: 'Total Projects', value: '12', icon: 'Briefcase', color: 'blue' },
  { label: 'Ongoing', value: '04', icon: 'Clock', color: 'amber' },
  { label: 'Completed', value: '08', icon: 'CheckCircle', color: 'emerald' },
  { label: 'Amount Spent', value: '₹45,280', icon: 'IndianRupee', color: 'indigo' },
];

export const clientProjects = [
  {
    id: 1,
    title: 'Brand Identity Design',
    description: 'Create a complete brand identity system including logo, color palette, and brand guidelines for our new fintech startup.',
    status: 'Ongoing',
    progress: 65,
    deadline: '2024-04-15',
    budget: '₹5,00,000',
    category: 'Design',
    milestones: [
      { title: 'Initial Concepts', date: '2023-12-10', status: 'completed', description: 'Presenting first draft of logo designs' },
      { title: 'Brand Guidelines', date: '2024-01-05', status: 'completed', description: 'Developing the complete brand identity manual' },
      { title: 'Asset Delivery', date: '2024-02-15', status: 'pending', description: 'Final project files and documentation' }
    ],
    team: [
      { name: 'Arjun Sharma', role: 'Manager', avatar: 'AS' },
      { name: 'Sarah Miller', role: 'Employee', avatar: 'SM' },
      { name: 'John Doe', role: 'Freelancer', avatar: 'JD' }
    ]
  },
  {
    id: 2,
    title: 'E-commerce Website',
    description: 'Custom Next.js e-commerce platform with Stripe integration and headless CMS for content management.',
    status: 'Ongoing',
    progress: 40,
    deadline: '2024-05-20',
    budget: '₹12,50,000',
    category: 'Development',
    milestones: [
      { title: 'UI/UX Design', date: '2024-01-20', status: 'completed', description: 'Designing high-fidelity prototypes' },
      { title: 'Frontend Dev', date: '2024-03-10', status: 'pending', description: 'Building the UI components' },
      { title: 'Launch', date: '2024-05-20', status: 'pending', description: 'Going live on production' }
    ],
    team: [
      { name: 'Arjun Sharma', role: 'Manager', avatar: 'AS' },
      { name: 'Mike Ross', role: 'Employee', avatar: 'MR' }
    ]
  },
  {
    id: 3,
    title: 'SEO & Social Media',
    description: 'Comprehensive SEO strategy and weekly social media content management for LinkedIn and Twitter.',
    status: 'Completed',
    progress: 100,
    deadline: '2023-12-30',
    budget: '₹3,20,000',
    category: 'Marketing',
    milestones: [
      { title: 'Audit', date: '2023-11-01', status: 'completed', description: 'Initial website and social audit' },
      { title: 'Implementation', date: '2023-12-30', status: 'completed', description: 'Final reports and handover' }
    ],
    team: [
      { name: 'Arjun Sharma', role: 'Manager', avatar: 'AS' },
      { name: 'Elena Gilbert', role: 'Employee', avatar: 'EG' }
    ]
  }
];

export const clientMessages = [
  {
    id: 1,
    sender: 'Arjun Sharma',
    role: 'Manager',
    avatar: 'AS',
    text: "Hi! How's the progress looking for the brand identities?",
    time: '10:30 AM',
    isMe: false
  },
  {
    id: 2,
    sender: 'Sarah Miller',
    role: 'Employee',
    avatar: 'SM',
    text: "I've just uploaded the latest drafts. Please check the assets folder.",
    time: '10:35 AM',
    isMe: false
  },
  {
    id: 3,
    sender: 'Arjun Sharma',
    role: 'Manager',
    avatar: 'AS',
    text: "Excellent work Sarah. Client, let us know your thoughts!",
    time: '11:00 AM',
    isMe: false
  }
];

export const recentActivity = [
  { id: 1, text: 'Arjun Sharma updated Brand Identity milestones', time: '2h ago', type: 'update' },
  { id: 2, text: 'Sarah Miller sent a message in Brand Identity chat', time: '4h ago', type: 'message' },
  { id: 3, text: 'Project E-commerce Website progress updated to 40%', time: '1d ago', type: 'progress' },
  { id: 4, text: 'New project request "Mobile App" submitted', time: '2d ago', type: 'request' }
];
