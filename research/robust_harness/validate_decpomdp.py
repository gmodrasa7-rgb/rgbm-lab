"""JSON Schema plus semantic completeness validation for tabular Dec-POMDPs."""
import itertools,json
from collections import defaultdict
from pathlib import Path
from jsonschema import Draft202012Validator

def validate_spec(spec,schema):
    Draft202012Validator.check_schema(schema)
    errors=sorted(Draft202012Validator(schema).iter_errors(spec),key=lambda e:list(e.path))
    if errors: raise ValueError("schema validation failed: "+"; ".join(f"{list(e.path)}: {e.message}" for e in errors))
    agents=spec["agents"]; ids=[a["id"] for a in agents]
    if len(set(ids))!=len(ids): raise ValueError("agent IDs must be unique")
    states=spec["states"]; state_set=set(states)
    action_products=list(itertools.product(*(a["actions"] for a in agents)))
    observation_products=list(itertools.product(*(a["observations"] for a in agents)))
    expected_actions={tuple(sorted(zip(ids,joint))) for joint in action_products}
    expected_observations={tuple(sorted(zip(ids,joint))) for joint in observation_products}
    canonical=lambda m:tuple(sorted(m.items()))
    initial=spec["initial_state_distribution"]
    if {x["state"] for x in initial}!=state_set or len(initial)!=len(states):
        raise ValueError("initial distribution must contain every state exactly once")
    if abs(sum(x["probability"] for x in initial)-1)>1e-9: raise ValueError("initial-state probabilities must sum to one")
    trans=defaultdict(float); trans_rows=set()
    for row in spec["transition_model"]:
        if row["state"] not in state_set or row["next_state"] not in state_set: raise ValueError("unknown state in transition")
        ja=canonical(row["joint_action"])
        if ja not in expected_actions: raise ValueError("invalid joint action in transition")
        key=(row["state"],ja); unique=(key,row["next_state"])
        if unique in trans_rows: raise ValueError("duplicate transition row")
        trans_rows.add(unique); trans[key]+=row["probability"]
    expected={(s,a) for s in states for a in expected_actions}
    if set(trans)!=expected: raise ValueError("transition model misses state/joint-action combinations")
    if any(abs(v-1)>1e-9 for v in trans.values()): raise ValueError("transition probabilities must sum to one")
    rewards=set()
    for row in spec["reward_model"]:
        key=(row["state"],canonical(row["joint_action"]))
        if row["state"] not in state_set or key[1] not in expected_actions: raise ValueError("invalid reward state/action")
        if set(row["rewards"])!=set(ids): raise ValueError("one reward per agent is required")
        if key in rewards: raise ValueError("duplicate reward row")
        rewards.add(key)
    if rewards!=expected: raise ValueError("reward model misses state/joint-action combinations")
    obs=defaultdict(float); obs_rows=set()
    for row in spec["observation_model"]:
        if row["next_state"] not in state_set: raise ValueError("unknown next state in observation model")
        ja=canonical(row["joint_action"]); jo=canonical(row["joint_observation"])
        if ja not in expected_actions or jo not in expected_observations: raise ValueError("invalid joint action/observation")
        key=(row["next_state"],ja); unique=(key,jo)
        if unique in obs_rows: raise ValueError("duplicate observation row")
        obs_rows.add(unique); obs[key]+=row["probability"]
    expected_obs={(s,a) for s in states for a in expected_actions}
    if set(obs)!=expected_obs: raise ValueError("observation model misses next-state/joint-action combinations")
    if any(abs(v-1)>1e-9 for v in obs.values()): raise ValueError("observation probabilities must sum to one")
    return {"status":"VALID","states":len(states),"agents":len(agents),"joint_actions":len(expected_actions),
      "transition_rows":len(trans_rows),"reward_rows":len(rewards),"observation_rows":len(obs_rows)}

def validate_files(spec_path,schema_path):
    spec=json.loads(Path(spec_path).read_text(encoding="utf-8"))
    schema=json.loads(Path(schema_path).read_text(encoding="utf-8"))
    return validate_spec(spec,schema)
