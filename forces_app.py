import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# --- Page Configuration and State Management ---
st.set_page_config(layout="wide", page_title="Forces & Motion: The Three Laws", page_icon="⚛️")

# Initialize session state for navigation and quiz results
if 'page' not in st.session_state:
    st.session_state.page = 'Home'
if 'show_answers' not in st.session_state:
    st.session_state.show_answers = False
if 'show_all_mcq_answers' not in st.session_state:
    st.session_state.show_all_mcq_answers = False
if 'selected_law' not in st.session_state:
    st.session_state.selected_law = "Law 1: Inertia"
if 'selected_type' not in st.session_state:
    st.session_state.selected_type = "Multiple Choice"

# --- Helper Functions ---
def set_page(page_name):
    """Changes the current page in session state."""
    st.session_state.page = page_name
    st.session_state.show_answers = False
    st.session_state.show_all_mcq_answers = False

# --- Home Page ---
def home_page():
    """Renders the main home page with an introduction."""
    st.title("Forces & Motion: An Interactive Learning Journey 🚀")
    st.markdown("""
    Welcome to your personal physics tutor! This app is designed to help you master **Newton's Three Laws of Motion** through interactive content, engaging simulations, and a final assessment.

    The content is tailored for an 8th-grade level, using relatable examples and clear explanations to make physics concepts easy to understand.

    **What you'll find here:**
    - **📚 Content:** A detailed review of each of Newton's Laws.
    - **🧪 Simulations:** Hands-on experiments to see physics in action.
    - **❓ Assessment:** Practice questions and a final quiz to test your knowledge.
    """)
    st.image("https://placehold.co/800x400/292F36/E1E5E8?text=Welcome+to+Forces+and+Motion+App", use_column_width=True)

# --- Educational Content Page ---
def content_page():
    """Renders the educational content section."""
    st.title("📚 Educational Content")
    
    st.header("An Introduction to Forces")
    st.markdown("""
    A **force** is a push or a pull on an object. Forces are measured in **Newtons (N)**, named after Sir Isaac Newton, the person who discovered the laws we're about to explore. Forces have both a strength (magnitude) and a direction.
    """)
    st.image("https://placehold.co/800x200/292F36/E1E5E8?text=Force+is+a+push+or+a+pull", use_column_width=True)
    
    st.markdown("---")
    st.header("Newton's First Law: The Law of Inertia")
    st.markdown("""
    Newton's First Law states: **An object at rest stays at rest and an object in motion stays in motion with the same speed and in the same direction unless acted upon by an unbalanced force.**

    This law is all about **inertia**, which is an object's tendency to resist changes in its state of motion. Think about it this way: a heavy object has more inertia than a light one. It's much harder to get a bowling ball moving than it is to get a tennis ball moving because the bowling ball has more inertia.
    
    The key here is **unbalanced forces**. If all the forces on an object are balanced, the object won't change its motion. If it's standing still, it will stay still. If it's moving, it will continue to move at a constant speed in a straight line. It's only when a net, or unbalanced, force acts on it that its motion changes (it speeds up, slows down, or changes direction).
    """)
    st.image("https://placehold.co/800x400/292F36/E1E5E8?text=First+Law+Examples", use_column_width=True, caption="An object in motion (like a hockey puck on ice) will continue moving until friction or another force stops it.")

    st.markdown("---")
    st.header("Newton's Second Law: The Law of Acceleration")
    st.markdown("""
    Newton's Second Law is often described by the famous equation: $F_{net} = m \cdot a$.
    
    * $F_{net}$ is the **Net Force** (the total force after all pushes and pulls are added up).
    * $m$ is the **Mass** of the object.
    * $a$ is the **Acceleration** of the object.
    
    This law tells us that the acceleration of an object is directly related to the net force and inversely related to its mass.
    
    * **More Force, More Acceleration:** If you push a shopping cart with more force, it will accelerate faster.
    * **More Mass, Less Acceleration:** If you push an empty shopping cart and a full one with the *same force*, the empty one will accelerate faster because it has less mass.
    
    This law is a powerful tool for calculating how things move.
    """)
    st.image("https://placehold.co/800x400/292F36/E1E5E8?text=Second+Law+F=ma", use_column_width=True, caption="A larger force on the same mass results in a larger acceleration.")

    st.markdown("---")
    st.header("Newton's Third Law: The Law of Action-Reaction")
    st.markdown("""
    Newton's Third Law states: **For every action, there is an equal and opposite reaction.**
    
    This law can be tricky, but the key is to remember that the action and reaction forces act on **different objects**. They are a force pair. The forces are always equal in strength and opposite in direction.
    
    Here's a great example:
    * **Action:** A rocket engine pushes hot gas **downward**.
    * **Reaction:** The hot gas pushes the rocket **upward**.
    
    Even though the forces are equal, the effects are different because of Newton's Second Law ($F=ma$). The rocket has a massive amount of mass compared to the gas, so the upward force causes it to accelerate slowly, while the downward force on the gas causes it to accelerate away very quickly.
    """)
    st.image("https://placehold.co/800x400/292F36/E1E5E8?text=Third+Law+Examples", use_column_width=True, caption="The action of the swimmer pushing the wall causes an equal and opposite reaction force from the wall pushing the swimmer.")
    
# --- Simulations Page ---
def simulations_page():
    """Renders the interactive simulations section."""
    st.title("🧪 Interactive Simulations")
    
    simulation_choice = st.selectbox(
        "Choose a simulation to explore:",
        ["Force Balance Simulator", "Acceleration Visualizer"]
    )

    if simulation_choice == "Force Balance Simulator":
        st.subheader("Visualize Balanced and Unbalanced Forces (Law 1)")
        st.write("Use the sliders to add forces and see the resulting net force and motion.")
        
        col1, col2 = st.columns(2)
        with col1:
            force_right = st.slider("Force to the Right (N)", 0, 50, 20, key="f_right")
            force_left = st.slider("Force to the Left (N)", 0, 50, 15, key="f_left")
        
        net_force_sim = force_right - force_left
        
        col_net, col_motion = st.columns(2)
        with col_net:
            st.metric(label="Net Force", value=f"{net_force_sim} N")
        with col_motion:
            if net_force_sim > 0:
                st.info("The object will accelerate to the RIGHT.")
            elif net_force_sim < 0:
                st.info("The object will accelerate to the LEFT.")
            else:
                st.success("The forces are balanced! The object's motion will not change.")

        # Force Diagram Visualization
        fig, ax = plt.subplots(figsize=(8, 3))
        ax.set_xlim(-50, 50)
        ax.set_ylim(-1, 1)
        ax.axvline(0, color='gray', linestyle='--')
        
        ax.annotate(f"{force_right} N", xy=(force_right / 2, 0.5), ha='center', fontsize=12, color='green')
        ax.arrow(0, 0, force_right, 0, head_width=0.4, head_length=1.5, fc='green', ec='green', length_includes_head=True)
        
        ax.annotate(f"{force_left} N", xy=(-force_left / 2, -0.5), ha='center', fontsize=12, color='red')
        ax.arrow(0, 0, -force_left, 0, head_width=0.4, head_length=1.5, fc='red', ec='red', length_includes_head=True)

        if net_force_sim != 0:
            ax.annotate(f"Net Force: {net_force_sim} N", xy=(0, 0), xytext=(net_force_sim / 2, 0.8), ha='center', fontsize=14, color='blue', arrowprops=dict(facecolor='blue', shrink=0.05, width=1, head_width=5, head_length=3))

        ax.set_yticks([])
        ax.axis('off')
        st.pyplot(fig)

    elif simulation_choice == "Acceleration Visualizer":
        st.subheader("Position and Velocity Graphs (Law 2)")
        st.write("Explore how changing acceleration and mass affects an object's motion graphs.")
        
        col1, col2 = st.columns(2)
        with col1:
            acceleration_viz = st.slider("Acceleration (m/s²)", -5.0, 5.0, 1.0, step=0.1, key="av_acc")
        with col2:
            initial_velocity = st.slider("Initial Velocity (m/s)", -10.0, 10.0, 0.0, step=0.1, key="av_vel")
        
        t = np.linspace(0, 10, 100)
        velocity_viz = initial_velocity + acceleration_viz * t
        position_viz = initial_velocity * t + 0.5 * acceleration_viz * t**2
        
        col_pos, col_vel = st.columns(2)
        with col_pos:
            st.markdown("#### Position vs. Time")
            fig_pos, ax_pos = plt.subplots(figsize=(6, 4))
            ax_pos.plot(t, position_viz)
            ax_pos.set_xlabel("Time (s)")
            ax_pos.set_ylabel("Position (m)")
            ax_pos.set_title("Position-Time Graph")
            ax_pos.grid(True)
            st.pyplot(fig_pos)
            
        with col_vel:
            st.markdown("#### Velocity vs. Time")
            fig_vel, ax_vel = plt.subplots(figsize=(6, 4))
            ax_vel.plot(t, velocity_viz)
            ax_vel.set_xlabel("Time (s)")
            ax_vel.set_ylabel("Velocity (m/s)")
            ax_vel.set_title("Velocity-Time Graph")
            ax_vel.grid(True)
            st.pyplot(fig_vel)

# --- Assessment Page ---
def assessment_page():
    """Renders the assessment and quiz section."""
    st.title("❓ Assessment")
    st.markdown("Test your knowledge of the three laws of motion.")
    
    st.session_state.selected_law = st.selectbox("Choose a Law to Test:", ["Law 1: Inertia", "Law 2: F=ma", "Law 3: Action-Reaction"], key="select_law")
    st.session_state.selected_type = st.selectbox("Choose a Question Type:", ["Multiple Choice", "Short Answer"], key="select_type")

    # --- LAW 1 QUESTIONS ---
    if st.session_state.selected_law == "Law 1: Inertia":
        if st.session_state.selected_type == "Multiple Choice":
            st.header("Law 1: Multiple Choice Questions")
            questions = [
                {"q": "A car suddenly stops. Why do you continue to move forward?", "o": ["Gravity pulls you forward.", "An unbalanced force pushes you.", "You have inertia, which resists a change in motion.", "The car's brakes are faulty."], "a": "You have inertia, which resists a change in motion.", "e": "Your body wants to continue moving forward due to inertia. The seatbelt provides an unbalanced force to stop you."},
                {"q": "Which object has the most inertia?", "o": ["A feather", "A bowling ball", "A tennis ball", "A baseball"], "a": "A bowling ball", "e": "Inertia is a measure of an object's mass. The bowling ball has the most mass, so it has the most inertia and is the hardest to get moving or to stop."},
                {"q": "A book sits on a table. The force of gravity pulls the book down, but the book does not move. Why?", "o": ["The book's mass is too small.", "The table is applying an upward force.", "The force of gravity is not strong enough.", "There is no net force acting on the book."], "a": "There is no net force acting on the book.", "e": "The table exerts an upward force (normal force) that is equal and opposite to the downward force of gravity. These forces are balanced, so the net force is zero and the book's motion does not change."},
                {"q": "What happens to a soccer ball rolling on the grass if no one kicks it again?", "o": ["It speeds up due to gravity.", "It slows down and stops due to friction.", "It continues rolling forever.", "It moves in a circle."], "a": "It slows down and stops due to friction.", "e": "Friction from the grass and air resistance are unbalanced forces that act on the ball, causing it to slow down and eventually stop."},
                {"q": "Which of these is an example of an unbalanced force?", "o": ["A car driving at a constant speed.", "A book sitting on a shelf.", "A pendulum at the bottom of its swing.", "A person pushing a swing and it begins to move."], "a": "A person pushing a swing and it begins to move.", "e": "When the person pushes the swing, they are applying a force that is greater than the opposing forces (like friction). This creates a net force that causes the swing's motion to change (it accelerates)."},
                {"q": "If an astronaut pushes a small asteroid in space, what will the asteroid do?", "o": ["It will stop after a few seconds.", "It will float away at a constant velocity.", "It will speed up forever.", "It will get stuck to the astronaut."], "a": "It will float away at a constant velocity.", "e": "In the vacuum of space, there is no air resistance or friction. So, according to the law of inertia, the asteroid will continue to move at a constant speed in a straight line forever, unless another force acts on it."},
                {"q": "What force causes an object to slow down when you roll it across a rough surface?", "o": ["Gravity", "Normal force", "Tension", "Friction"], "a": "Friction", "e": "Friction is the force that opposes motion. The rougher the surface, the greater the friction force, and the faster the object will slow down."},
                {"q": "A student pushes a desk with a force of 10 N, and the friction force is 10 N. What is the net force on the desk?", "o": ["20 N", "10 N", "0 N", "5 N"], "a": "0 N", "e": "The forces are equal in magnitude (10 N) and opposite in direction. They cancel each other out, resulting in a net force of 0 N. The desk will not accelerate."},
                {"q": "What is the primary factor that determines an object's inertia?", "o": ["Its color", "Its weight", "Its temperature", "Its mass"], "a": "Its mass", "e": "Inertia is directly proportional to mass. An object's mass is the measure of the amount of matter in it, and the more matter it has, the more it will resist changes in its motion."},
                {"q": "If all forces on a moving object are balanced, what will its acceleration be?", "o": ["Positive", "Negative", "Zero", "Changing"], "a": "Zero", "e": "When forces are balanced, the net force is zero. According to Newton's Second Law ($F=ma$), if $F$ is zero, then $a$ must also be zero. This means the object's velocity is not changing."},
            ]
        elif st.session_state.selected_type == "Short Answer":
            st.header("Law 1: Short Answer Questions")
            questions = [
                {"q": "Explain in your own words what inertia is and give a real-world example.", "e": "Inertia is an object's resistance to a change in motion. For example, when a bus suddenly stops, you lurch forward because your body wants to continue moving due to its inertia. The seatbelt provides the unbalanced force to stop you."},
                {"q": "Why does a hockey puck slide for a long time on ice, but a soccer ball stops quickly on grass?", "e": "The ice has very little friction, so the hockey puck experiences almost no unbalanced force, allowing it to maintain its motion for a long time (low inertia). The grass, however, has a lot of friction, which is an unbalanced force that quickly slows the soccer ball down."},
                {"q": "What is the key difference between balanced and unbalanced forces? How does this relate to motion?", "e": "Balanced forces are equal and opposite, resulting in zero net force. Unbalanced forces are not equal, resulting in a net force greater than zero. Balanced forces do not cause a change in motion (an object stays still or moves at a constant velocity), while unbalanced forces cause an object to accelerate (speed up, slow down, or change direction)."},
                {"q": "An object is moving at a constant speed in a straight line. Describe the forces acting on it.", "e": "The forces are balanced. The object is in motion, but its velocity (speed and direction) is not changing. This means the net force on the object is zero, and it is following the law of inertia."},
                {"q": "A person is standing on the floor. Identify the two main forces acting on them and explain why they are not accelerating.", "e": "The two main forces are gravity pulling the person down and the normal force from the floor pushing the person up. They are not accelerating because these two forces are equal and opposite, meaning they are balanced and the net force is zero."},
                {"q": "Imagine you are in space and you push a heavy object. What happens to the object and why?", "e": "The object will move away from you at a constant velocity. Because there is no air resistance or friction in space, there are no forces to slow the object down, so it will continue to move in a straight line forever after your initial push."},
                {"q": "Draw a simple force diagram for a car sitting still in a parking lot. What is the net force?", "e": "The diagram should show a downward arrow labeled 'Gravity' and an upward arrow labeled 'Normal Force' of equal length. The net force is zero because the forces are balanced."},
                {"q": "If you throw a ball straight up into the air, what forces are acting on it as it rises? How does this relate to its changing motion?", "e": "As the ball rises, gravity is pulling it downward. This is an unbalanced force that causes the ball to slow down (a negative acceleration) until it momentarily stops at its highest point."},
                {"q": "Why do we wear seatbelts in a car? Use the concept of inertia in your answer.", "e": "When a car stops suddenly, our bodies want to continue moving forward due to inertia. The seatbelt provides the unbalanced force needed to stop our bodies from continuing to move forward and hitting the dashboard or windshield."},
                {"q": "A pendulum swings back and forth. At what point in its swing is its motion most directly related to the concept of inertia? Explain.", "e": "At the very bottom of its swing, the pendulum is moving fastest. It continues to move past the bottom point and up the other side due to its inertia, even though gravity is pulling it back down."},
            ]
    # --- LAW 2 QUESTIONS ---
    elif st.session_state.selected_law == "Law 2: F=ma":
        if st.session_state.selected_type == "Multiple Choice":
            st.header("Law 2: Multiple Choice Questions")
            questions = [
                {"q": "What is the acceleration of a 5 kg object if a 10 N force is applied to it?", "o": ["50 m/s²", "2 m/s²", "0.5 m/s²", "15 m/s²"], "a": "2 m/s²", "e": "Using the formula $a = F/m$, we get $a = 10 \text{ N} / 5 \text{ kg} = 2 \text{ m/s}^2$."},
                {"q": "A truck and a car are pushed with the same force. Which one will accelerate more?", "o": ["The truck", "The car", "They will accelerate the same", "It depends on the tires"], "a": "The car", "e": "Acceleration is inversely proportional to mass. Since the car has less mass than the truck, it will accelerate more when the same force is applied."},
                {"q": "What is the mass of an object that accelerates at 5 m/s² when a 50 N force is applied?", "o": ["10 kg", "250 kg", "0.1 kg", "45 kg"], "a": "10 kg", "e": "Using the formula $m = F/a$, we get $m = 50 \text{ N} / 5 \text{ m/s}^2 = 10 \text{ kg}$."},
                {"q": "The graph shows an object's velocity over time. What is the acceleration from 2 to 4 seconds?", "o": ["0 m/s²", "10 m/s²", "5 m/s²", "2 m/s²"], "a": "0 m/s²", "e": "From 2 to 4 seconds, the velocity is constant at 10 m/s. Since acceleration is the change in velocity, and there is no change, the acceleration is zero."},
                {"q": "Which graph represents an object with a constant negative acceleration?", "o": ["A graph with a flat line.", "A graph that slopes upwards.", "A graph that slopes downwards.", "A graph that is curved."], "a": "A graph that slopes downwards.", "e": "Negative acceleration means the velocity is decreasing over time. On a velocity vs. time graph, this is shown by a line that slopes downwards."},
                {"q": "A force of 10 N is applied to a 2 kg object. What is the object's acceleration?", "o": ["5 m/s²", "8 m/s²", "12 m/s²", "20 m/s²"], "a": "5 m/s²", "e": "Using the formula $a = F/m$, we get $a = 10 \text{ N} / 2 \text{ kg} = 5 \text{ m/s}^2$."},
                {"q": "If you push a toy car with a force of 10 N and it accelerates at 5 m/s², what is its mass?", "o": ["50 kg", "5 kg", "2 kg", "15 kg"], "a": "2 kg", "e": "Using the formula $m = F/a$, we get $m = 10 \text{ N} / 5 \text{ m/s}^2 = 2 \text{ kg}$."},
                {"q": "What is the net force on a 20 kg object accelerating at 3 m/s²?", "o": ["60 N", "23 N", "17 N", "0.15 N"], "a": "60 N", "e": "Using the formula $F = m \cdot a$, we get $F = 20 \text{ kg} \times 3 \text{ m/s}^2 = 60 \text{ N}$."},
                {"q": "In the diagram, a person is pushing a box with a force of 20 N. If the box has a mass of 5 kg and the friction force is 10 N, what is the box's acceleration?", "o": ["4 m/s²", "2 m/s²", "6 m/s²", "8 m/s²"], "a": "2 m/s²", "e": "First, find the net force: $F_{net} = 20 \text{ N} - 10 \text{ N} = 10 \text{ N}$. Then, use $a = F/m$: $a = 10 \text{ N} / 5 \text{ kg} = 2 \text{ m/s}^2$."},
                {"q": "A constant force is applied to an object. What will the object's motion look like on a velocity vs. time graph?", "o": ["A flat horizontal line.", "A curved line.", "A straight line that slopes upward or downward.", "A straight vertical line."], "a": "A straight line that slopes upward or downward.", "e": "A constant force results in a constant acceleration. On a velocity vs. time graph, constant acceleration is represented by a straight line with a constant slope."},
            ]
            
            # Additional code to generate the graph for question 4
            if st.session_state.selected_type == "Multiple Choice" and "The graph shows an object's velocity over time" in questions[3]['q']:
                fig, ax = plt.subplots(figsize=(6, 4))
                x = [0, 2, 4, 6]
                y = [0, 10, 10, 20]
                ax.plot(x, y, marker='o', linestyle='-')
                ax.set_xlabel("Time (s)")
                ax.set_ylabel("Velocity (m/s)")
                ax.set_title("Velocity vs. Time")
                ax.grid(True)
                st.pyplot(fig)
            
            # Additional code to generate diagram for question 9
            if st.session_state.selected_type == "Multiple Choice" and "In the diagram, a person is pushing a box" in questions[8]['q']:
                st.image("https://placehold.co/800x200/292F36/E1E5E8?text=Force+Diagram:+20N+pushing,+10N+friction", use_column_width=True)

        elif st.session_state.selected_type == "Short Answer":
            st.header("Law 2: Short Answer Questions")
            questions = [
                {"q": "Explain the relationship between force, mass, and acceleration using the equation $F=ma$.", "e": "The equation $F=ma$ shows that force is directly proportional to acceleration and mass. This means if you increase the force on an object, its acceleration will increase. If you increase its mass, its acceleration will decrease."},
                {"q": "A skateboarder pushes off with a certain force and accelerates. What would they have to do to accelerate more without changing their mass?", "e": "They would have to increase the force of their push. According to $F=ma$, if mass is constant, a larger force will result in a larger acceleration."},
                {"q": "Imagine a 2 kg bowling ball and a 0.5 kg basketball. If you apply a 10 N force to each, which one will accelerate more? By how much?", "e": "The basketball will accelerate more. Bowling ball: $a = 10 \text{ N} / 2 \text{ kg} = 5 \text{ m/s}^2$. Basketball: $a = 10 \text{ N} / 0.5 \text{ kg} = 20 \text{ m/s}^2$. The basketball's acceleration is 4 times greater."},
                {"q": "An object's velocity-time graph is a horizontal line. What does this tell you about the net force acting on the object? Explain.", "e": "A horizontal line on a velocity-time graph means the velocity is constant, so the acceleration is zero. According to Newton's Second Law ($F=ma$), if the acceleration is zero, the net force acting on the object must also be zero."},
                {"q": "What force is required to accelerate a 50 kg object at 4 m/s²?", "e": "Using the formula $F=ma$, we multiply the mass (50 kg) by the acceleration (4 m/s²). The required force is $50 \text{ kg} \times 4 \text{ m/s}^2 = 200 \text{ N}$."},
                {"q": "A constant force is applied to a moving object. Describe how its velocity changes over time.", "e": "Since the force is constant, the acceleration is also constant. This means the object's velocity will change at a steady rate. It will either speed up or slow down, but the rate of change will be the same."},
                {"q": "A car accelerates from 0 to 20 m/s in 5 seconds. If the car's mass is 1,000 kg, what is the net force acting on it?", "e": "First, calculate the acceleration: $a = (20 \text{ m/s} - 0 \text{ m/s}) / 5 \text{ s} = 4 \text{ m/s}^2$. Then use $F=ma$: $F = 1,000 \text{ kg} \times 4 \text{ m/s}^2 = 4,000 \text{ N}$."},
                {"q": "In the diagram, if the object is accelerating to the right, what must be true about the forces?", "e": "For the object to accelerate to the right, the net force must be to the right. This means the force to the right must be greater than the force to the left (the applied force is greater than the friction force)."},
                {"q": "If you throw a ball with a certain force and it accelerates, what would happen to its acceleration if you threw a heavier ball with the exact same force?", "e": "The heavier ball would have a smaller acceleration. According to Newton's Second Law ($a=F/m$), if the force is constant, increasing the mass will decrease the acceleration."},
                {"q": "A 10 kg object is pushed with a 30 N force and has a friction force of 10 N. What is its acceleration?", "e": "First, find the net force: $F_{net} = 30 \text{ N} - 10 \text{ N} = 20 \text{ N}$. Then, use $a = F/m$: $a = 20 \text{ N} / 10 \text{ kg} = 2 \text{ m/s}^2$."},
            ]
            if st.session_state.selected_type == "Short Answer" and "In the diagram" in questions[7]['q']:
                st.image("https://placehold.co/800x200/292F36/E1E5E8?text=Force+Diagram:+Left+Force+and+Right+Force", use_column_width=True)

    # --- LAW 3 QUESTIONS ---
    elif st.session_state.selected_law == "Law 3: Action-Reaction":
        if st.session_state.selected_type == "Multiple Choice":
            st.header("Law 3: Multiple Choice Questions")
            questions = [
                {"q": "When a swimmer pushes off a wall, what is the reaction force?", "o": ["The swimmer pushing on the water.", "The water pushing the swimmer.", "The wall pushing the swimmer.", "The swimmer floating away."], "a": "The wall pushing the swimmer.", "e": "The action is the swimmer pushing the wall. The equal and opposite reaction is the wall pushing on the swimmer, which is what causes the swimmer to accelerate away from the wall."},
                {"q": "A book rests on a table. The force of gravity pulls the book down. What is the reaction force to this?", "o": ["The book's mass pulling on the table.", "The table pushing up on the book.", "The book pulling up on the Earth.", "The book pushing down on the table."], "a": "The book pulling up on the Earth.", "e": "The action is the Earth pulling down on the book (gravity). The equal and opposite reaction is the book pulling up on the Earth."},
                {"q": "When a bird flies, it pushes air down with its wings. What is the reaction force?", "o": ["The air pushing the bird down.", "The bird pushing the air forward.", "The air pushing the bird up.", "The air pushing the bird backward."], "a": "The air pushing the bird up.", "e": "The action is the bird pushing the air down. The equal and opposite reaction is the air pushing the bird up, which is how the bird is able to get lift and fly."},
                {"q": "A baseball player hits a ball. The ball flies far away, but the bat does not. Why?", "o": ["The ball is smaller than the bat.", "The force on the ball is greater than the force on the bat.", "The forces are equal, but the bat's mass is much larger.", "The ball has more inertia."], "a": "The forces are equal, but the bat's mass is much larger.", "e": "The force the bat applies to the ball is equal to the force the ball applies to the bat. However, since the bat has much more mass, the force has a much smaller effect on its motion (a = F/m)."},
                {"q": "What is the key takeaway from Newton's Third Law?", "o": ["Action and reaction forces cancel each other out.", "Action and reaction forces act on the same object.", "Action and reaction forces are a pair that act on different objects.", "Action forces are always greater than reaction forces."], "a": "Action and reaction forces are a pair that act on different objects.", "e": "This is the most important part of the third law. The forces in an action-reaction pair never cancel because they act on different objects."},
                {"q": "A person jumps off a skateboard. The person moves forward and the skateboard moves backward. Why?", "o": ["The person pushed the skateboard backward.", "The person and the skateboard pushed off each other.", "The skateboard has less mass.", "The person applied more force."], "a": "The person and the skateboard pushed off each other.", "e": "The person pushes the skateboard backward (action), and the skateboard pushes the person forward (reaction). This is a perfect example of an action-reaction pair."},
                {"q": "When a cannon fires, the cannonball moves forward and the cannon moves backward. What is this backward movement called?", "o": ["Recoil", "Gravity", "Friction", "Acceleration"], "a": "Recoil", "e": "The backward movement of the cannon is called recoil. It is the equal and opposite reaction to the force that pushes the cannonball forward."},
                {"q": "In the diagram, a rocket pushes hot gas downward. What is the reaction force?", "o": ["The gas pushing the rocket down.", "The rocket pushing the gas up.", "The gas pushing the rocket up.", "Gravity pulling the rocket down."], "a": "The gas pushing the rocket up.", "e": "The action force is the rocket pushing the hot gas downward. The reaction is the hot gas pushing the rocket upward, which is what gives the rocket its thrust."},
                {"q": "A bird pushes down on a branch with its feet. What is the reaction force?", "o": ["The bird's wings pushing down on the air.", "The branch pushing up on the bird's feet.", "The bird's weight pulling down.", "The bird pushing down on the ground."], "a": "The branch pushing up on the bird's feet.", "e": "The action is the bird pushing down on the branch. The equal and opposite reaction is the branch pushing up on the bird, which supports the bird and prevents it from falling."},
                {"q": "What force allows a fish to swim forward?", "o": ["Its gills pushing water forward.", "Its fins pushing water backward.", "The water pushing its fins forward.", "The water pushing its fins backward."], "a": "Its fins pushing water backward.", "e": "The fish pushes water backward (action), and the water pushes the fish forward (reaction), propelling the fish through the water."},
            ]
            if st.session_state.selected_type == "Multiple Choice" and "In the diagram, a rocket pushes hot gas downward" in questions[7]['q']:
                st.image("https://placehold.co/800x400/292F36/E1E5E8?text=Action+Reaction+Rocket+Diagram", use_column_width=True)

        elif st.session_state.selected_type == "Short Answer":
            st.header("Law 3: Short Answer Questions")
            questions = [
                {"q": "When a rocket takes off, it pushes gas out of its engine. Explain how this relates to Newton's Third Law.", "e": "The rocket's engine pushes hot gas downward, which is the 'action' force. According to the third law, there is an equal and opposite 'reaction' force of the gas pushing the rocket upward. It is this upward reaction force that lifts the rocket into the air."},
                {"q": "You are standing on a skateboard and you push a wall. What are the two forces in this action-reaction pair? What happens to you and why?", "e": "The two forces are you pushing on the wall (action) and the wall pushing on you (reaction). Because the wall pushes you, you will accelerate backward, away from the wall."},
                {"q": "A person is walking on the ground. What is the action-reaction pair that allows them to move forward?", "e": "The action force is the person's foot pushing backward on the ground. The reaction force is the ground pushing forward on the person's foot. This forward push from the ground is what propels them forward."},
                {"q": "Why is it important that action and reaction forces act on different objects?", "e": "If they acted on the same object, they would always cancel each other out, and nothing would ever accelerate. The fact that they act on different objects means a net force can be created on one of the objects, causing it to accelerate."},
                {"q": "Why does a large truck have a smaller recoil than a small car when they have a head-on collision, even though the forces are equal?", "e": "The forces are equal due to the third law, but the effects are different due to the second law ($F=ma$). The truck has a much larger mass, so the equal force causes a much smaller acceleration (recoil) than it does on the car."},
                {"q": "How does a person jump off the ground? Use the concept of action-reaction forces in your explanation.", "e": "The person's legs push down on the ground (action). The ground pushes back up on the person's feet with an equal and opposite force (reaction). This upward force from the ground is greater than the person's weight, creating a net upward force that causes the person to accelerate up into the air."},
                {"q": "A baseball hits a baseball bat. Is the force of the bat on the ball greater than, less than, or equal to the force of the ball on the bat? Explain.", "e": "The forces are equal. According to Newton's Third Law, the force of the bat on the ball is equal in magnitude and opposite in direction to the force of the ball on the bat. The ball accelerates more because its mass is much smaller."},
                {"q": "What is the force pair involved when a boat is pushed away from a dock?", "e": "The action is the person on the boat pushing the dock. The reaction is the dock pushing the boat away. These forces are equal and opposite, and they act on different objects."},
                {"q": "When you fire a water gun, the water shoots out forward. What is the reaction force that pushes the gun backward?", "e": "The action is the gun pushing the water forward. The reaction is the water pushing the gun backward. You can feel this 'recoil' as the gun moves slightly in your hand."},
                {"q": "An ice skater pushes off a wall and glides backward. What is the action and what is the reaction in this situation?", "e": "The action is the skater pushing the wall. The reaction is the wall pushing the skater. It is this reaction force that causes the skater to accelerate and move backward."},
            ]
    
    # --- Universal Assessment Rendering Logic ---
    if st.session_state.selected_type == "Multiple Choice":
        with st.form(f"mcq_form_{st.session_state.selected_law}"):
            for i, q_data in enumerate(questions):
                st.markdown(f"**Question {i+1}:** {q_data['q']}")
                st.radio("Choose one:", q_data['o'], key=f"mcq_q_{st.session_state.selected_law}_{i}")
                st.markdown("---")
            
            submitted = st.form_submit_button("Check All Answers")
            if submitted:
                st.session_state.show_all_mcq_answers = True
                
            if st.session_state.show_all_mcq_answers:
                st.subheader("Results")
                correct_count = 0
                for i, q_data in enumerate(questions):
                    user_ans = st.session_state[f"mcq_q_{st.session_state.selected_law}_{i}"]
                    is_correct = (user_ans == q_data['a'])
                    
                    if is_correct:
                        st.markdown(f"**Question {i+1}:** ✅ Correct!")
                        correct_count += 1
                    else:
                        st.markdown(f"**Question {i+1}:** ❌ Incorrect. The correct answer is: **{q_data['a']}**")
                    
                    with st.expander(f"Explanation for Question {i+1}"):
                        st.markdown(q_data['e'])
                    st.markdown("---")
                
                st.markdown(f"**Your Score:** {correct_count}/{len(questions)}")
                if st.button("Try Again"):
                    st.session_state.show_all_mcq_answers = False
                    st.rerun()

    elif st.session_state.selected_type == "Short Answer":
        for i, q_data in enumerate(questions):
            st.markdown(f"**Question {i+1}:** {q_data['q']}")
            st.text_area("Your Answer:", key=f"sa_q_{st.session_state.selected_law}_{i}", height=100)
            
            if st.button(f"Show Mark Scheme for Question {i+1}"):
                st.session_state.show_answers = True

            if st.session_state.show_answers:
                st.info(f"**Mark Scheme:**")
                st.markdown(q_data['e'])
                st.markdown("---")
            
            if st.button("Reset Short Answers"):
                st.session_state.show_answers = False
                st.rerun()
                
# --- Main App Logic ---
def main():
    """Controls the page navigation based on session state."""
    with st.sidebar:
        st.title("Navigation")
        if st.button("Home", use_container_width=True):
            set_page("Home")
        if st.button("📚 Content", use_container_width=True):
            set_page("Content")
        if st.button("🧪 Simulations", use_container_width=True):
            set_page("Simulations")
        if st.button("❓ Assessment", use_container_width=True):
            set_page("Assessment")

    if st.session_state.page == 'Home':
        home_page()
    elif st.session_state.page == 'Content':
        content_page()
    elif st.session_state.page == 'Simulations':
        simulations_page()
    elif st.session_state.page == 'Assessment':
        assessment_page()

if __name__ == "__main__":
    main()