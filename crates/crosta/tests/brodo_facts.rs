//! What the design takes from brodo (ARCHITECTURE.md §4), held by running brodo, so that a
//! release that changes one of them is seen before anything rests on it.

use brodo::error::HermiteError;
use brodo::field::Field;
use brodo::hermite::{Crossing, Crossings, Hermite};
use brodo::topology::Topology;
use brodo::tree::Axis;

type Outcome = Result<(), Box<dyn std::error::Error>>;

/// The index in its leaf of a lattice point of the leaf at the origin.
fn place(point: [usize; 3]) -> usize {
    point[0] + 8 * point[1] + 64 * point[2]
}

/// Hermite data on one leaf whose lattice points `inside` are solid, with a crossing at the
/// middle of each edge of `edges`, given by its lower point, its axis and its normal's sign.
fn hermite(inside: &[usize], edges: &[(usize, usize, f32)]) -> Result<Hermite, HermiteError> {
    let empty = Topology::new();
    let mut edit = empty.edit();
    edit.activate([0, 0, 0])?;
    let (t, _remap) = edit.commit()?;
    let leaf = t.leaf_numbers().next().ok_or(HermiteError::Missing("a leaf"))?;
    let mut signs = Field::new(&t, 0_u8);
    for &p in inside {
        signs.leaf_mut(&t, leaf)?[p] = 1;
    }
    let mut on_axis: [Vec<(usize, Crossing)>; 3] = Default::default();
    for &(at, axis, sign) in edges {
        let mut normal = [0.0; 3];
        normal[axis] = sign;
        on_axis[axis].push((at, Crossing::new(0.5, normal, 0)));
    }
    let mut crossings = Crossings::builder(&t);
    crossings.leaf(leaf, [&on_axis[0], &on_axis[1], &on_axis[2]])?;
    Hermite::new(t, signs, crossings.build()?, Vec::new())
}

/// The six edges about a single solid lattice point: the crossing on the edge to the point
/// below it on each axis, then the one on its own.
fn about(p: [usize; 3]) -> Vec<(usize, usize, f32)> {
    let mut edges = Vec::new();
    for axis in 0..3 {
        let mut below = p;
        below[axis] -= 1;
        edges.push((place(below), axis, -1.0));
        edges.push((place(p), axis, 1.0));
    }
    edges
}

/// Signs lie at lattice points, voxels' corners, and an edge whose ends differ holds one
/// crossing: so an element made of voxels has its corners where the signs are.
#[test]
fn an_edge_whose_ends_differ_holds_one_crossing() -> Outcome {
    let p = [3, 3, 3];
    let set = hermite(&[place(p)], &about(p))?;
    assert_eq!(set.crossings().len(), 6);
    let leaf = set.topology().leaf_numbers().next().ok_or("a leaf")?;
    let own = set.crossings().get(leaf, Axis::ALL[0], place(p)).ok_or("a crossing")?;
    assert_eq!(own.normal.map(f32::to_bits), [1.0_f32, 0.0, 0.0].map(f32::to_bits));
    Ok(())
}

/// An edge whose ends are both outside holds no crossing, so a wall lying between two
/// lattice points leaves no trace in the data: crosta cannot find it there.
#[test]
fn a_wall_between_two_lattice_points_cannot_be_held() {
    let p = [3, 3, 3];
    let mut edges = about(p);
    edges.push((place([6, 6, 6]), 0, 1.0));
    edges.sort_by_key(|&(at, axis, _)| (axis, at));
    let refused = hermite(&[place(p)], &edges);
    assert!(matches!(
        refused,
        Err(HermiteError::Violation { at: Some([6, 6, 6]), axis: Some(axis), .. })
            if axis == Axis::ALL[0]
    ));
}
