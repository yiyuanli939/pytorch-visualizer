/** TypeScript types matching the trace engine's Python schema. */

export interface TensorState {
	name: string;
	shape: number[];
	dtype: string;
	device: string;
	requires_grad: boolean;
	grad_fn: string | null;
	min: number | null;
	max: number | null;
	mean: number | null;
	std: number | null;
	histogram: number[] | null;
	histogram_edges: number[] | null;
	values: number[] | number[][] | null;
}

export interface StackFrame {
	func_name: string;
	locals: Record<string, string>;
}

export interface PythonState {
	globals: Record<string, string>;
	stack_frames: StackFrame[];
	stdout: string;
}

export interface GraphNode {
	id: string;
	label: string;
	node_type: 'operation' | 'parameter' | 'input' | 'output';
	tensor_shape: number[] | null;
}

export interface GraphEdge {
	source: string;
	target: string;
}

export interface ComputationalGraph {
	nodes: GraphNode[];
	edges: GraphEdge[];
	highlighted_node: string | null;
}

export interface LayerActivation {
	module_name: string;
	module_type: string;
	input_shape: number[][];
	output_shape: number[];
	activation_stats: Record<string, number> | null;
}

export interface GradientInfo {
	param_name: string;
	shape: number[];
	min: number;
	max: number;
	mean: number;
	std: number;
	norm: number;
}

export interface TrainingMetrics {
	loss: number | null;
	epoch: number | null;
	batch: number | null;
	lr: number | null;
}

export interface TraceStep {
	step_id: number;
	line_number: number;
	event_type: string;
	code_context: string;
	python_state: PythonState | null;
	tensor_states: TensorState[];
	computational_graph: ComputationalGraph | null;
	layer_activations: LayerActivation[];
	gradients: GradientInfo[];
	training_metrics: TrainingMetrics | null;
}

export interface ExecutionTrace {
	code: string;
	total_steps: number;
	steps: TraceStep[];
	error: string | null;
	stdout: string;
}
