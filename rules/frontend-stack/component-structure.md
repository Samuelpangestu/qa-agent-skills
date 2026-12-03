---
id: QA-FE-001
title: "Component Structure Standards"
category: frontend-stack
severity: WARNING
domains: web
public: true
last_updated: 2026-12-04
source: React/Vue best practices, web-test-core review prompts
---

# QA-FE-001: Component Structure Standards

## Deskripsi

Standar struktur komponen frontend untuk memastikan maintainability, reusability, dan consistency. Rule ini mencakup props validation, default values, component composition, dan separation of concerns.

## Kapan Berlaku

- Saat membuat komponen React/Vue/Angular baru
- Saat refactoring komponen existing
- Saat review komponen frontend
- Saat mengimplementasi component library

## Cara Patuh

### 1. Props Validation (WAJIB)

**WAJIB:** Validasi semua props yang diterima komponen untuk mencegah runtime errors.

**❌ SALAH:**
```javascript
// No props validation
function UserProfile({ user, showAvatar }) {
  return (
    <div>
      {showAvatar && <img src={user.avatar} />}
      <h1>{user.name}</h1>
    </div>
  );
}
```

**✅ BENAR:**
```javascript
import PropTypes from 'prop-types';

function UserProfile({ user, showAvatar = true }) {
  return (
    <div>
      {showAvatar && <img src={user.avatar} alt={user.name} />}
      <h1>{user.name}</h1>
    </div>
  );
}

UserProfile.propTypes = {
  user: PropTypes.shape({
    id: PropTypes.number.isRequired,
    name: PropTypes.string.isRequired,
    avatar: PropTypes.string
  }).isRequired,
  showAvatar: PropTypes.bool
};
```

### 2. Default Props (RECOMMENDED)

**RECOMMENDED:** Berikan default values untuk props optional untuk mencegah undefined errors.

**❌ SALAH:**
```javascript
function Button({ label, onClick, disabled }) {
  return (
    <button onClick={onClick} disabled={disabled}>
      {label}
    </button>
  );
}
```

**✅ BENAR:**
```javascript
function Button({ 
  label, 
  onClick, 
  disabled = false,
  variant = 'primary' 
}) {
  return (
    <button 
      onClick={onClick} 
      disabled={disabled}
      className={`btn btn-${variant}`}
    >
      {label}
    </button>
  );
}

Button.defaultProps = {
  disabled: false,
  variant: 'primary'
};
```

### 3. Component Composition (RECOMMENDED)

**RECOMMENDED:** Gunakan composition over inheritance untuk reusability.

**❌ SALAH:**
```javascript
// Monolithic component with too many responsibilities
function UserDashboard({ user, showStats, showPosts, showFriends }) {
  return (
    <div>
      <UserProfile user={user} />
      {showStats && <UserStats userId={user.id} />}
      {showPosts && <UserPosts userId={user.id} />}
      {showFriends && <UserFriends userId={user.id} />}
    </div>
  );
}
```

**✅ BENAR:**
```javascript
// Composable components
function UserDashboard({ user, sections = ['profile', 'stats'] }) {
  return (
    <div className="dashboard">
      <UserProfile user={user} />
      {sections.includes('stats') && <UserStats userId={user.id} />}
      {sections.includes('posts') && <UserPosts userId={user.id} />}
      {sections.includes('friends') && <UserFriends userId={user.id} />}
    </div>
  );
}
```

### 4. Separation of Concerns (WAJIB)

**WAJIB:** Pisahkan logic, data fetching, dan presentation dalam komponen.

**❌ SALAH:**
```javascript
// Mixed concerns
function ProductList() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  
  useEffect(() => {
    fetch('/api/products')
      .then(res => res.json())
      .then(data => {
        setProducts(data);
        setLoading(false);
      });
  }, []);
  
  if (loading) return <div>Loading...</div>;
  
  return (
    <ul>
      {products.map(product => (
        <li key={product.id}>{product.name}</li>
      ))}
    </ul>
  );
}
```

**✅ BENAR:**
```javascript
// Custom hook for data fetching
function useProducts() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  
  useEffect(() => {
    fetch('/api/products')
      .then(res => res.json())
      .then(data => {
        setProducts(data);
        setLoading(false);
      });
  }, []);
  
  return { products, loading };
}

// Presentation component
function ProductList() {
  const { products, loading } = useProducts();
  
  if (loading) return <LoadingSpinner />;
  
  return (
    <ul>
      {products.map(product => (
        <ProductItem key={product.id} product={product} />
      ))}
    </ul>
  );
}
```

### 5. Component Naming (WAJIB)

**WAJIB:** Gunakan PascalCase untuk komponen dan descriptive names.

**❌ SALAH:**
```javascript
// Bad naming
function btn({ label }) { return <button>{label}</button>; }
function comp1() { return <div>...</div>; }
function temp() { return <div>...</div>; }
```

**✅ BENAR:**
```javascript
// Good naming
function PrimaryButton({ label }) { return <button>{label}</button>; }
function UserProfileCard() { return <div>...</div>; }
function ProductGrid() { return <div>...</div>; }
```

## Severity

- **BLOCKER:** Missing props validation for required props
- **WARNING:** Missing default props, mixed concerns, poor naming
- **INFO:** Using composition patterns, custom hooks

## Referensi

- [React PropTypes Documentation](https://reactjs.org/docs/typechecking-with-proptypes.html)
- [Vue Props Validation](https://vuejs.org/guide/components/props.html)
- [React Composition Patterns](https://reactjs.org/docs/composition-vs-inheritance.html)
- [Clean Component Architecture](https://medium.com/@alexmngn/how-to-better-organize-your-react-applications-12a3d21e9b90)
