# Data Model: Intermediate Todo CLI Application

## 1. Overview

This document defines the data structures and relationships for the Intermediate Todo In-Memory CLI Application. The application maintains all data in memory only, with no persistence to external storage.

## 2. Core Entity: Task

### 2.1 Task Entity Definition

The Task entity is the central data structure of the application:

```python
@dataclass
class Task:
    id: int                    # Unique auto-incrementing identifier
    title: str                 # Required task title (non-empty)
    description: Optional[str] # Optional task description
    completed: bool           # Completion status (default: False)
    priority: str             # Priority level: "High", "Medium", "Low" (default: "Medium")
    tags: List[str]           # List of tags for categorization (default: empty list)
    created_at: str           # ISO 8601 timestamp of creation (auto-generated)
```

### 2.2 Field Specifications

| Field | Type | Required | Default | Constraints | Description |
|-------|------|----------|---------|-------------|-------------|
| id | int | Yes | Auto-increment | Positive integer | Unique identifier, auto-generated |
| title | str | Yes | N/A | Non-empty string | Task title, required for all tasks |
| description | Optional[str] | No | None | Max reasonable length | Optional detailed description |
| completed | bool | Yes | False | Boolean | Task completion status |
| priority | str | Yes | "Medium" | One of: "High", "Medium", "Low" | Task priority level |
| tags | List[str] | No | [] | List of strings | Categorization tags |
| created_at | str | Yes | Auto-generated | ISO 8601 format | Timestamp of task creation |

### 2.3 Field Validation Rules

- **id**: Auto-incremented starting from 1, unique across all tasks
- **title**: Must be a non-empty string after stripping whitespace
- **description**: Optional, can be None or empty string
- **completed**: Boolean value, False by default
- **priority**: Must be one of "High", "Medium", or "Low" (case-sensitive), defaults to "Medium"
- **tags**: List of strings, defaults to empty list
- **created_at**: Auto-generated in ISO 8601 format at task creation

## 3. Storage Model

### 3.1 In-Memory Storage Structure

The application uses a dictionary-based in-memory storage system:

```python
# Internal storage structure
_tasks: Dict[int, Task] = {}
_next_id: int = 1
```

### 3.2 Storage Operations

The storage layer provides these core operations:

1. **Create**: Add a new task with auto-incremented ID
2. **Read**: Retrieve task by ID or get all tasks
3. **Update**: Modify existing task fields
4. **Delete**: Remove task by ID
5. **Search**: Find tasks by keyword in title/description
6. **Filter**: Get tasks matching specific criteria (status, priority, tags)
7. **Sort**: Order tasks by different criteria (alpha, priority, date)

## 4. Relationships

### 4.1 Task Relationships

Since this is a simple todo application, there are no complex relationships between tasks. Each task is independent.

### 4.2 Categorization

Tasks can be categorized through:
- **Priority**: High/Medium/Low classification
- **Tags**: Flexible list of string labels for grouping

## 5. Data Constraints

### 5.1 Validation Constraints

1. **Uniqueness**: Task IDs must be unique
2. **Completeness**: Required fields (id, title, completed, priority, created_at) must have values
3. **Domain**: Priority values restricted to "High", "Medium", "Low"
4. **Format**: created_at must be in ISO 8601 format
5. **Integrity**: Title cannot be empty or only whitespace

### 5.2 Business Rules

1. **Auto-increment**: New tasks receive the next available ID
2. **Default Priority**: New tasks default to "Medium" priority
3. **Default Status**: New tasks are initially incomplete (completed = False)
4. **Timestamp**: Creation timestamp is automatically set at task creation
5. **Tag Management**: Tags are stored as a list of strings without duplicates

## 6. Data Access Patterns

### 6.1 Common Access Patterns

1. **Get All Tasks**: Retrieve entire task list for display
2. **Get Single Task**: Retrieve specific task by ID
3. **Search Tasks**: Find tasks containing specific keywords
4. **Filter Tasks**: Get subset of tasks matching criteria
5. **Sort Tasks**: Order tasks by various attributes
6. **Update Task**: Modify specific fields of an existing task

### 6.2 Performance Considerations

Since all data is stored in memory:
- **Get by ID**: O(1) operation using dictionary lookup
- **Get All**: O(n) operation to retrieve all tasks
- **Search**: O(n) operation scanning all tasks
- **Filter**: O(n) operation scanning all tasks
- **Sort**: O(n log n) operation using Python's sort

## 7. Data Lifecycle

### 7.1 Task Lifecycle

1. **Creation**: Task is created with auto-generated ID and timestamp
2. **Modification**: Task fields can be updated (except ID and created_at)
3. **Completion**: Task completion status can be toggled
4. **Deletion**: Task is permanently removed from memory
5. **Expiration**: Task data is lost when application terminates

### 7.2 Memory Management

- All data exists only in memory during application runtime
- No data is persisted to disk or external storage
- Memory is freed when application terminates
- No explicit memory management required (handled by Python GC)

## 8. Error Handling

### 8.1 Data-Related Errors

1. **Invalid Priority**: Attempt to set priority to invalid value
2. **Empty Title**: Attempt to create task with empty title
3. **Missing Task**: Attempt to access non-existent task by ID
4. **Invalid ID**: Attempt to use non-integer ID value

### 8.2 Error Response Strategy

- Return appropriate error messages to calling functions
- Maintain data integrity during error conditions
- Preserve existing data when errors occur during operations