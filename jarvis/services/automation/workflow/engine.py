"""
🔄 JARVIS Workflow Engine
Orchestrate multi-step automation workflows
"""

import time
import traceback
from typing import Callable, Any, Optional, List, Dict
from dataclasses import dataclass, field
from enum import Enum
from concurrent.futures import ThreadPoolExecutor, as_completed


class StepStatus(Enum):
    """Workflow step status"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


@dataclass
class WorkflowStep:
    """
    Single workflow step
    
    Attributes:
        name: Step name
        action: Function to execute
        args: Function arguments
        kwargs: Function keyword arguments
        timeout: Max execution time (seconds)
        retry_count: Number of retries on failure
        retry_delay: Delay between retries (seconds)
        on_failure: Action to take on failure (skip/stop/retry)
        condition: Optional condition function (returns bool)
    """
    name: str
    action: Callable
    args: tuple = field(default_factory=tuple)
    kwargs: dict = field(default_factory=dict)
    timeout: int = 30
    retry_count: int = 3
    retry_delay: float = 1.0
    on_failure: str = "stop"  # skip, stop, retry
    condition: Optional[Callable] = None
    
    # Runtime state
    status: StepStatus = StepStatus.PENDING
    result: Any = None
    error: Optional[str] = None
    start_time: float = 0
    end_time: float = 0


@dataclass
class WorkflowResult:
    """
    Workflow execution result
    
    Attributes:
        success: Overall success status
        steps: List of executed steps
        total_time: Total execution time
        failed_steps: List of failed step names
    """
    success: bool
    steps: List[WorkflowStep]
    total_time: float
    failed_steps: List[str] = field(default_factory=list)


class WorkflowEngine:
    """
    Multi-step automation workflow orchestrator
    
    Features:
    - Sequential execution
    - Parallel execution
    - Conditional logic
    - Error handling & retry
    - Progress tracking
    """
    
    def __init__(self):
        """Initialize workflow engine"""
        self.current_workflow: Optional[str] = None
        self.steps: List[WorkflowStep] = []
        
        print("🔄 Workflow Engine initialized")
    
    def add_step(
        self,
        name: str,
        action: Callable,
        args: tuple = (),
        kwargs: dict = None,
        timeout: int = 30,
        retry_count: int = 3,
        retry_delay: float = 1.0,
        on_failure: str = "stop",
        condition: Optional[Callable] = None
    ) -> WorkflowStep:
        """
        Add step to workflow
        
        Args:
            name: Step name
            action: Function to execute
            args: Function arguments
            kwargs: Function keyword arguments
            timeout: Max execution time
            retry_count: Number of retries
            retry_delay: Delay between retries
            on_failure: Action on failure (skip/stop/retry)
            condition: Optional condition check
        
        Returns:
            Created workflow step
        """
        step = WorkflowStep(
            name=name,
            action=action,
            args=args,
            kwargs=kwargs or {},
            timeout=timeout,
            retry_count=retry_count,
            retry_delay=retry_delay,
            on_failure=on_failure,
            condition=condition
        )
        
        self.steps.append(step)
        print(f"➕ Added step: {name}")
        
        return step
    
    def _execute_step(self, step: WorkflowStep) -> bool:
        """
        Execute single workflow step
        
        Args:
            step: Step to execute
        
        Returns:
            Success status
        """
        print(f"\n▶️  Executing: {step.name}")
        
        # Check condition
        if step.condition:
            try:
                if not step.condition():
                    print(f"⏭️  Skipped (condition not met): {step.name}")
                    step.status = StepStatus.SKIPPED
                    return True
            except Exception as e:
                print(f"❌ Condition check failed: {e}")
                step.status = StepStatus.FAILED
                step.error = str(e)
                return False
        
        # Execute with retry
        for attempt in range(step.retry_count):
            try:
                step.status = StepStatus.RUNNING
                step.start_time = time.time()
                
                # Execute action
                print(f"🔄 Attempt {attempt + 1}/{step.retry_count}")
                result = step.action(*step.args, **step.kwargs)
                
                step.end_time = time.time()
                step.result = result
                step.status = StepStatus.COMPLETED
                
                duration = step.end_time - step.start_time
                print(f"✅ Completed: {step.name} ({duration:.2f}s)")
                
                return True
                
            except Exception as e:
                step.end_time = time.time()
                step.error = str(e)
                
                print(f"❌ Failed: {step.name}")
                print(f"   Error: {e}")
                
                # Retry logic
                if attempt < step.retry_count - 1:
                    print(f"🔄 Retrying in {step.retry_delay}s...")
                    time.sleep(step.retry_delay)
                else:
                    # Final failure
                    step.status = StepStatus.FAILED
                    
                    if step.on_failure == "skip":
                        print(f"⏭️  Skipping to next step")
                        return True
                    elif step.on_failure == "stop":
                        print(f"🛑 Stopping workflow")
                        return False
                    
        return False
    
    def execute_sequential(
        self,
        steps: Optional[List[WorkflowStep]] = None,
        workflow_name: str = "Sequential Workflow"
    ) -> WorkflowResult:
        """
        Execute steps sequentially
        
        Args:
            steps: Steps to execute (None = use added steps)
            workflow_name: Workflow name
        
        Returns:
            Workflow result
        """
        print(f"""
╔══════════════════════════════════════════════════╗
║  🔄 EXECUTING WORKFLOW: {workflow_name:<20} ║
╚══════════════════════════════════════════════════╝
        """)
        
        self.current_workflow = workflow_name
        execution_steps = steps or self.steps
        
        start_time = time.time()
        failed_steps = []
        
        # Execute each step
        for i, step in enumerate(execution_steps, 1):
            print(f"\n📍 Step {i}/{len(execution_steps)}")
            
            success = self._execute_step(step)
            
            if not success:
                failed_steps.append(step.name)
                
                if step.on_failure == "stop":
                    print(f"\n🛑 Workflow stopped at: {step.name}")
                    break
        
        # Calculate result
        end_time = time.time()
        total_time = end_time - start_time
        
        success = len(failed_steps) == 0
        
        result = WorkflowResult(
            success=success,
            steps=execution_steps,
            total_time=total_time,
            failed_steps=failed_steps
        )
        
        # Print summary
        print(f"""
╔══════════════════════════════════════════════════╗
║              📊 WORKFLOW SUMMARY                 ║
╚══════════════════════════════════════════════════╝

Status: {'✅ SUCCESS' if success else '❌ FAILED'}
Total Time: {total_time:.2f}s
Steps Executed: {len(execution_steps)}
Completed: {sum(1 for s in execution_steps if s.status == StepStatus.COMPLETED)}
Failed: {len(failed_steps)}
Skipped: {sum(1 for s in execution_steps if s.status == StepStatus.SKIPPED)}
        """)
        
        if failed_steps:
            print(f"Failed Steps: {', '.join(failed_steps)}")
        
        return result
    
    def execute_parallel(
        self,
        steps: Optional[List[WorkflowStep]] = None,
        max_workers: int = 5,
        workflow_name: str = "Parallel Workflow"
    ) -> WorkflowResult:
        """
        Execute steps in parallel
        
        Args:
            steps: Steps to execute
            max_workers: Max parallel threads
            workflow_name: Workflow name
        
        Returns:
            Workflow result
        """
        print(f"""
╔══════════════════════════════════════════════════╗
║  ⚡ EXECUTING PARALLEL: {workflow_name:<20} ║
╚══════════════════════════════════════════════════╝
        """)
        
        self.current_workflow = workflow_name
        execution_steps = steps or self.steps
        
        start_time = time.time()
        failed_steps = []
        
        # Execute in parallel
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # Submit all tasks
            future_to_step = {
                executor.submit(self._execute_step, step): step
                for step in execution_steps
            }
            
            # Wait for completion
            for future in as_completed(future_to_step):
                step = future_to_step[future]
                
                try:
                    success = future.result()
                    
                    if not success:
                        failed_steps.append(step.name)
                        
                except Exception as e:
                    print(f"❌ Thread error: {step.name} - {e}")
                    failed_steps.append(step.name)
        
        # Calculate result
        end_time = time.time()
        total_time = end_time - start_time
        
        success = len(failed_steps) == 0
        
        result = WorkflowResult(
            success=success,
            steps=execution_steps,
            total_time=total_time,
            failed_steps=failed_steps
        )
        
        # Print summary
        print(f"""
╔══════════════════════════════════════════════════╗
║              📊 WORKFLOW SUMMARY                 ║
╚══════════════════════════════════════════════════╝

Status: {'✅ SUCCESS' if success else '❌ FAILED'}
Total Time: {total_time:.2f}s (parallel)
Steps Executed: {len(execution_steps)}
Completed: {sum(1 for s in execution_steps if s.status == StepStatus.COMPLETED)}
Failed: {len(failed_steps)}
        """)
        
        if failed_steps:
            print(f"Failed Steps: {', '.join(failed_steps)}")
        
        return result
    
    def clear_steps(self):
        """Clear all steps"""
        self.steps = []
        print("🗑️  Steps cleared")


# Pre-built workflows

def morning_routine_workflow() -> List[WorkflowStep]:
    """
    Morning routine example workflow
    
    Steps:
    1. Check weather
    2. Read calendar
    3. Check emails
    4. Open work apps
    5. Play music
    """
    
    def check_weather():
        print("🌤️  Checking weather...")
        time.sleep(1)
        return "Sunny, 25°C"
    
    def read_calendar():
        print("📅 Reading calendar...")
        time.sleep(1)
        return "3 meetings today"
    
    def check_emails():
        print("📧 Checking emails...")
        time.sleep(1)
        return "5 unread emails"
    
    def open_apps():
        print("💻 Opening work apps...")
        time.sleep(1)
        return "Chrome, VSCode, Teams opened"
    
    def play_music():
        print("🎵 Playing music...")
        time.sleep(1)
        return "Lofi hip hop playing"
    
    return [
        WorkflowStep(name="Check Weather", action=check_weather),
        WorkflowStep(name="Read Calendar", action=read_calendar),
        WorkflowStep(name="Check Emails", action=check_emails),
        WorkflowStep(name="Open Apps", action=open_apps),
        WorkflowStep(name="Play Music", action=play_music)
    ]


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║       🔄 JARVIS WORKFLOW ENGINE DEMO 🔄         ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create workflow engine
    engine = WorkflowEngine()
    
    print("\n🧪 Test 1: Sequential Workflow")
    print("=" * 50)
    
    # Add steps
    engine.add_step(
        name="Greet User",
        action=lambda: print("👋 Hello! Starting workflow...")
    )
    
    engine.add_step(
        name="Process Data",
        action=lambda: time.sleep(1) or print("📊 Processing...")
    )
    
    engine.add_step(
        name="Save Results",
        action=lambda: print("💾 Saving...")
    )
    
    # Execute
    result = engine.execute_sequential()
    
    print(f"\n✅ Sequential test complete!")
    print(f"   Success: {result.success}")
    print(f"   Time: {result.total_time:.2f}s")
    
    # Clear for next test
    engine.clear_steps()
    
    print("\n\n🧪 Test 2: Parallel Workflow")
    print("=" * 50)
    
    # Add parallel tasks
    for i in range(5):
        engine.add_step(
            name=f"Task {i+1}",
            action=lambda x=i: time.sleep(1) or print(f"   ✅ Task {x+1} done")
        )
    
    # Execute in parallel
    result = engine.execute_parallel(max_workers=3)
    
    print(f"\n✅ Parallel test complete!")
    print(f"   Success: {result.success}")
    print(f"   Time: {result.total_time:.2f}s")
    
    # Clear for next test
    engine.clear_steps()
    
    print("\n\n🧪 Test 3: Morning Routine")
    print("=" * 50)
    
    # Execute pre-built workflow
    morning_steps = morning_routine_workflow()
    result = engine.execute_sequential(
        steps=morning_steps,
        workflow_name="Morning Routine"
    )
    
    print(f"\n✅ All tests complete!")
