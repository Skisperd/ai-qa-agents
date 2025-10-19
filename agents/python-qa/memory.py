"""
Memory Management for QA Agent
Provides persistent memory similar to Claude Code's #add memory feature
"""

import json
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime


class MemoryManager:
    """Manages persistent memories for the agent"""

    def __init__(self, memory_dir: str = None, agent_name: str = "default"):
        """
        Initialize memory manager

        Args:
            memory_dir: Directory to store memories (default: ./memories)
            agent_name: Name of the agent (used for separate memory files)
        """
        if memory_dir is None:
            memory_dir = Path(__file__).parent / "memories"
        else:
            memory_dir = Path(memory_dir)

        self.memory_dir = memory_dir
        self.agent_name = agent_name
        self.memory_file = self.memory_dir / f"{agent_name}_memories.json"

        # Ensure directory exists
        self.memory_dir.mkdir(parents=True, exist_ok=True)

        # Load existing memories
        self.memories = self._load_memories()

    def _load_memories(self) -> List[Dict[str, Any]]:
        """Load memories from file"""
        if self.memory_file.exists():
            try:
                with open(self.memory_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return []
        return []

    def _save_memories(self):
        """Save memories to file"""
        try:
            with open(self.memory_file, 'w', encoding='utf-8') as f:
                json.dump(self.memories, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving memories: {e}")

    def add_memory(self, content: str, tags: List[str] = None) -> Dict[str, Any]:
        """
        Add a new memory

        Args:
            content: The memory content
            tags: Optional tags for categorization

        Returns:
            Result dict with success status
        """
        if not content.strip():
            return {"success": False, "error": "Memory content cannot be empty"}

        memory = {
            "id": len(self.memories) + 1,
            "content": content.strip(),
            "tags": tags or [],
            "created_at": datetime.now().isoformat(),
            "active": True
        }

        self.memories.append(memory)
        self._save_memories()

        return {
            "success": True,
            "memory_id": memory["id"],
            "message": f"Memory #{memory['id']} added successfully"
        }

    def list_memories(self, active_only: bool = True) -> List[Dict[str, Any]]:
        """
        List all memories

        Args:
            active_only: Only return active memories

        Returns:
            List of memories
        """
        if active_only:
            return [m for m in self.memories if m.get("active", True)]
        return self.memories

    def remove_memory(self, memory_id: int) -> Dict[str, Any]:
        """
        Remove a memory (marks as inactive)

        Args:
            memory_id: ID of the memory to remove

        Returns:
            Result dict with success status
        """
        for memory in self.memories:
            if memory["id"] == memory_id:
                memory["active"] = False
                self._save_memories()
                return {
                    "success": True,
                    "message": f"Memory #{memory_id} removed"
                }

        return {
            "success": False,
            "error": f"Memory #{memory_id} not found"
        }

    def clear_all_memories(self) -> Dict[str, Any]:
        """
        Clear all memories

        Returns:
            Result dict with success status
        """
        count = len([m for m in self.memories if m.get("active", True)])

        for memory in self.memories:
            memory["active"] = False

        self._save_memories()

        return {
            "success": True,
            "message": f"Cleared {count} memories"
        }

    def get_memories_as_context(self) -> str:
        """
        Get all active memories formatted for injection into system prompt

        Returns:
            Formatted string with all memories
        """
        active_memories = self.list_memories(active_only=True)

        if not active_memories:
            return ""

        context = "\n\nPERSISTENT MEMORIES (User Preferences & Instructions):\n"
        context += "=" * 60 + "\n"

        for memory in active_memories:
            tags_str = f" [{', '.join(memory['tags'])}]" if memory.get('tags') else ""
            context += f"- {memory['content']}{tags_str}\n"

        context += "=" * 60 + "\n"
        context += "IMPORTANT: Always follow these preferences and instructions.\n"

        return context

    def search_memories(self, query: str) -> List[Dict[str, Any]]:
        """
        Search memories by content

        Args:
            query: Search query

        Returns:
            List of matching memories
        """
        query_lower = query.lower()
        return [
            m for m in self.list_memories(active_only=True)
            if query_lower in m["content"].lower()
        ]

    def get_stats(self) -> Dict[str, Any]:
        """Get memory statistics"""
        active_memories = self.list_memories(active_only=True)

        return {
            "total_memories": len(self.memories),
            "active_memories": len(active_memories),
            "storage_location": str(self.memory_file)
        }
