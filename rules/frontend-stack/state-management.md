---
id: QA-FE-002
title: "State Management Standards"
category: frontend-stack
severity: WARNING
domains: web
public: true
last_updated: 2026-12-04
source: React/Vue state management best practices
---

# QA-FE-002: State Management Standards

## Deskripsi

Standar pengelolaan state di frontend untuk memastikan data consistency, prevent unnecessary re-renders, dan maintainable code. Rule ini mencakup local state, global state, state normalization, dan state updates.

## Kapan Berlaku

- Saat mengimplementasi state management di React/Vue/Angular
- Saat menggunakan Redux, Vuex, Context API, atau state management library lainnya
- Saat melakukan data fetching dan caching
- Saat refactor komponen yang menggunakan state

## Cara Patuh

### 1. Local vs Global State (WAJIB)

**WAJIB:** Gunakan local state untuk UI-only state, global state untuk shared data.

**❌ SALAH:**
```javascript
// Using global state for UI-only state
const [isModalOpen, setIsModalOpen] = useGlobalState('isModalOpen');

// Using local state for shared data
function UserProfile() {
  const [user, setUser] = useState(null);
  // This user data needs to be shared with other components
}
```

**✅ BENAR:**
```javascript
// Local state for UI-only
function Modal() {
  const [isOpen, setIsOpen] = useState(false);
  // isOpen is only used by this component
}

// Global state for shared data
function UserProfile() {
  const user = useGlobalState(state => state.user);
  // user is shared across multiple components
}
```

### 2. State Normalization (RECOMMENDED)

**RECOMMENDED:** Normalize state structure untuk complex data, hindari nested objects.

**❌ SALAH:**
```javascript
// Nested state structure
const state = {
  users: [
    {
      id: 1,
      name: 'John',
      posts: [
        { id: 1, title: 'Post 1', comments: [...] },
        { id: 2, title: 'Post 2', comments: [...] }
      ]
    }
  ]
};
```

**✅ BENAR:**
```javascript
// Normalized state structure
const state = {
  users: {
    byId: {
      1: { id: 1, name: 'John', postIds: [1, 2] }
    },
    allIds: [1]
  },
  posts: {
    byId: {
      1: { id: 1, title: 'Post 1', userId: 1, commentIds: [...] },
      2: { id: 2, title: 'Post 2', userId: 1, commentIds: [...] }
    },
    allIds: [1, 2]
  }
};
```

### 3. Immutable State Updates (WAJIB)

**WAJIB:** Selalu buat new object/array saat update state, jangan mutate langsung.

**❌ SALAH:**
```javascript
// Mutating state directly
function addTodo(todo) {
  state.todos.push(todo); // Direct mutation!
  setState(state);
}

// Mutating nested state
function updateUserName(userId, newName) {
  state.users[userId].name = newName; // Direct mutation!
  setState(state);
}
```

**✅ BENAR:**
```javascript
// Immutable update
function addTodo(todo) {
  setState({
    ...state,
    todos: [...state.todos, todo]
  });
}

// Immutable nested update
function updateUserName(userId, newName) {
  setState({
    ...state,
    users: {
      ...state.users,
      [userId]: {
        ...state.users[userId],
        name: newName
      }
    }
  });
}
```

### 4. Derived State (RECOMMENDED)

**RECOMMENDED:** Compute derived state instead of storing it.

**❌ SALAH:**
```javascript
// Storing derived state
function ShoppingCart({ items }) {
  const [total, setTotal] = useState(0);
  const [itemCount, setItemCount] = useState(0);
  
  useEffect(() => {
    setTotal(items.reduce((sum, item) => sum + item.price, 0));
    setItemCount(items.length);
  }, [items]);
  
  return <div>Total: ${total}, Items: {itemCount}</div>;
}
```

**✅ BENAR:**
```javascript
// Computing derived state
function ShoppingCart({ items }) {
  const total = items.reduce((sum, item) => sum + item.price, 0);
  const itemCount = items.length;
  
  return <div>Total: ${total}, Items: {itemCount}</div>;
}
```

### 5. State Colocation (RECOMMENDED)

**RECOMMENDED:** Keep state as close as possible to where it's used.

**❌ SALAH:**
```javascript
// State too high in the tree
function App() {
  const [searchQuery, setSearchQuery] = useState('');
  
  return (
    <div>
      <Header />
      <MainContent searchQuery={searchQuery} setSearchQuery={setSearchQuery} />
      <Footer />
    </div>
  );
}
```

**✅ BENAR:**
```javascript
// State colocated with usage
function App() {
  return (
    <div>
      <Header />
      <MainContent />
      <Footer />
    </div>
  );
}

function MainContent() {
  const [searchQuery, setSearchQuery] = useState('');
  
  return (
    <div>
      <SearchBar query={searchQuery} onChange={setSearchQuery} />
      <SearchResults query={searchQuery} />
    </div>
  );
}
```

## Severity

- **BLOCKER:** Direct state mutation
- **WARNING:** Storing derived state, improper local/global state usage, non-normalized state
- **INFO:** Using state colocation, memoization

## Referensi

- [Redux Style Guide](https://redux.js.org/style-guide/)
- [React State Management Best Practices](https://reactjs.org/docs/optimizing-performance.html)
- [Vuex Best Practices](https://vuex.vuejs.org/guide/)
- [State Colocation](https://kentcdodds.com/blog/state-colocation)
