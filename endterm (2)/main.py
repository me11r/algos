"""
Main entry point for the System Simulator.
Demonstrates all three data structures working together.
"""

from simulator import SystemSimulator


def main():
    """
    Run the integrated system simulator demonstration.
    """
    # Create system with 5 components (A, B, C, D, E)
    system = SystemSimulator(5)
    
    # Phase 1: Submit tasks
    print("PHASE 1: TASK SUBMISSION")
    
    system.submit_task(
        task_id=101,
        description="Connect Component A to B",
        components=['A', 'B'],
        priority=0
    )
    system.submit_task(
        task_id=102,
        description="Connect Component B to C",
        components=['B', 'C'],
        priority=0
    )
    system.submit_task(
        task_id=103,
        description="Connect Component D to E",
        components=['D', 'E'],
        priority=1
    )
    system.submit_task(
        task_id=104,
        description="Connect Component C to D",
        components=['C', 'D'],
        priority=0
    )
    
    # Phase 2: Process tasks
    print("\n")
    print("PHASE 2: TASK PROCESSING")
    
    system.process_next_task()
    system.process_next_task()
    system.process_next_task()
    system.process_next_task()
    
    # Phase 3: Query connectivity
    print("\n")
    print("PHASE 3: CONNECTIVITY QUERIES")
    
    print("Testing component connectivity:")
    system.check_connectivity('A', 'B')
    system.check_connectivity('A', 'C')
    system.check_connectivity('A', 'D')
    system.check_connectivity('A', 'E')
    system.check_connectivity('B', 'E')
    
    # Phase 4: System status
    print("\n")
    print("PHASE 4: SYSTEM OVERVIEW")
    
    system.get_system_status()
    system.get_connectivity_info()
    
    # Phase 5: Undo operations
    print("\n")
    print("PHASE 5: UNDO OPERATIONS")
    
    system.undo_last_task()
    system.undo_last_task()
    
    # Phase 6: Final status
    print("\n")
    print("PHASE 6: FINAL SYSTEM STATUS")
    
    system.get_system_status()
    
    # Additional demonstration: Process remaining queued tasks
    print("\n")
    print("PHASE 7: ADDITIONAL OPERATIONS")
    
    # Submit more tasks
    system.submit_task(
        task_id=105,
        description="Connect Component A to D",
        components=['A', 'D'],
        priority=2
    )
    
    print(f"Current queue size: {system.task_queue.size()}")
    system.process_next_task()
    
    system.check_connectivity('A', 'D')
    system.get_system_status()
    
    print("\n")
    print("DEMONSTRATION COMPLETE")


if __name__ == "__main__":
    main()
